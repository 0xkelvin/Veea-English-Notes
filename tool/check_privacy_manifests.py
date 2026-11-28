#!/usr/bin/env python3
"""Check Veea source resources or an exported .app/.xcarchive, without credentials.

This validates declarations and bundle placement, not Apple approval, live data
practices, SDK signatures, or completeness of the SDK's declared API usage.
"""
import argparse
import json
from pathlib import Path
import plistlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
DIRECTORIES = ('Runner', 'GateMonitor', 'GateShieldAction',
               'GateShieldConfiguration', 'WordOfDayWidget')
CATEGORIES = {
    'NSPrivacyAccessedAPICategoryUserDefaults',
    'NSPrivacyAccessedAPICategoryFileTimestamp',
    'NSPrivacyAccessedAPICategorySystemBootTime',
    'NSPrivacyAccessedAPICategoryDiskSpace',
    'NSPrivacyAccessedAPICategoryActiveKeyboards',
}

def check(path, owned=False):
    data = plistlib.loads(path.read_bytes())
    if owned:
        assert data.get('NSPrivacyTracking') is False, f'{path}: tracking flag'
        assert data.get('NSPrivacyTrackingDomains') == [], f'{path}: tracking domains'
    for api in data.get('NSPrivacyAccessedAPITypes', []):
        assert api['NSPrivacyAccessedAPIType'] in CATEGORIES, f'{path}: invalid API category'
        reasons = api['NSPrivacyAccessedAPITypeReasons']
        assert reasons and all(isinstance(x, str) and x for x in reasons), f'{path}: missing reasons'
    for item in data.get('NSPrivacyCollectedDataTypes', []):
        for key in ('NSPrivacyCollectedDataTypeLinked', 'NSPrivacyCollectedDataTypeTracking'):
            assert isinstance(item[key], bool), f'{path}: {key} must be Boolean'
        assert item['NSPrivacyCollectedDataTypePurposes'], f'{path}: missing purpose'
    return data


def source():
    for name in DIRECTORIES:
        data = check(ROOT / 'ios' / name / 'PrivacyInfo.xcprivacy', owned=True)
        apis = data['NSPrivacyAccessedAPITypes']
        if name in ('Runner', 'WordOfDayWidget'):
            defaults = next(a for a in apis if a['NSPrivacyAccessedAPIType'] ==
                            'NSPrivacyAccessedAPICategoryUserDefaults')
            expected = {'CA92.1', '1C8F.1'} if name == 'Runner' else {'1C8F.1'}
            assert set(defaults['NSPrivacyAccessedAPITypeReasons']) == expected
        else:
            # Screen Time extensions share JSON files, not UserDefaults.
            assert apis == [], f'{name}: do not invent required-reason API use'
    project = ROOT / 'ios/Runner.xcodeproj/project.pbxproj'
    objects = json.loads(subprocess.check_output(
        ['plutil', '-convert', 'json', '-o', '-', str(project)]))['objects']
    for name in DIRECTORIES[:-1]:
        target_name = name if name == 'Runner' else name + 'Extension'
        target = next(v for v in objects.values()
                      if v.get('isa') == 'PBXNativeTarget' and v.get('name') == target_name)
        group = next(v for v in objects.values()
                     if v.get('isa') == 'PBXGroup' and v.get('path') == name)
        refs = {k for k in group['children']
                if objects[k].get('path') == 'PrivacyInfo.xcprivacy'}
        assert len(refs) == 1, f'{name}: missing/duplicate privacy file in group'
        resources = [objects[k] for k in target['buildPhases']
                     if objects[k]['isa'] == 'PBXResourcesBuildPhase']
        matches = [objects[k]['fileRef'] for phase in resources for k in phase['files']
                   if objects[k].get('fileRef') in refs]
        assert len(matches) == 1, f'{name}: manifest not copied exactly once'
    # Widget source is retained but its target is disabled for first launch.
    # Its synchronized group picks up the manifest if the target is restored.
    print('PASS: five source manifests; all four shipping targets copy their manifest')


def built_app(path):
    if path.suffix == '.xcarchive':
        apps = list((path / 'Products/Applications').glob('*.app'))
        assert len(apps) == 1, 'archive must contain one application'
        path = apps[0]
    assert path.is_dir() and path.suffix == '.app', 'expected .app or .xcarchive directory'
    info = plistlib.loads((path / 'Info.plist').read_bytes())
    print(f"Build: {info.get('CFBundleIdentifier')} "
          f"{info.get('CFBundleShortVersionString')} ({info.get('CFBundleVersion')})")
    bundles = [path] + sorted((path / 'PlugIns').glob('*.appex'))
    expected = {'GateMonitorExtension.appex', 'GateShieldActionExtension.appex',
                'GateShieldConfigurationExtension.appex'}
    assert expected <= {b.name for b in bundles}, 'missing Screen Time extension(s)'
    for bundle in bundles:
        manifest = bundle / 'PrivacyInfo.xcprivacy'
        assert manifest.is_file(), f'{bundle.name}: missing bundled privacy manifest'
        check(manifest, owned=True)
        print(f'PASS: {bundle.name}/PrivacyInfo.xcprivacy')
    all_manifests = sorted(path.rglob('PrivacyInfo.xcprivacy'))
    types = set()
    for manifest in all_manifests:
        data = check(manifest)
        types.update(x['NSPrivacyCollectedDataType']
                     for x in data.get('NSPrivacyCollectedDataTypes', []))
    print(f'PASS: parsed {len(all_manifests)} app/extension/SDK privacy manifests')
    print('Aggregate collected categories (review in App Store Connect):')
    for kind in sorted(types):
        print(f'  {kind}')
    print('Still required: Xcode Privacy Report, SDK/signature audit, live operator settings, signed-device QA.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app', type=Path, help='built .app or .xcarchive to inspect')
    args = parser.parse_args()
    try:
        if args.app:
            built_app(args.app.resolve())
        else:
            source()
    except (AssertionError, KeyError, ValueError, OSError, StopIteration) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
