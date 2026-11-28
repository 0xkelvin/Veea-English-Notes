# Veea English public privacy and support pages

Owner-selected operator: **CÔNG TY TNHH BLULEAP / BLULEAP COMPANY LIMITED**, tax ID **0318971941**, trading as BluLeap AI. Public contact: **viet.mai@bluleap.ai**. Publication does not test mailbox delivery.

Public, no sign-in:

- Privacy: <https://veea-english-support.airy-mars-3498.chatgpt.site/privacy/>
- Support: <https://veea-english-support.airy-mars-3498.chatgpt.site/support/>
- Deletion: <https://veea-english-support.airy-mars-3498.chatgpt.site/delete-account/>
- Credits: <https://veea-english-support.airy-mars-3498.chatgpt.site/licenses/>

Rebuild Vietnamese/English HTML/CSS with Python only:

```sh
python3 website/build.py
python3 -m http.server 8769 --directory website/dist --bind 127.0.0.1
```

No forms, JavaScript, external fonts, ad pixels or visitor analytics are embedded. Hosting may process request metadata. No backend credentials are needed. iOS OCR uses Apple Vision; stale ML Kit artifacts from other local checkouts do not describe this release.

## Publishing updates

The Sites project ID is in `.openai/hosting.json`. This GitHub directory is the maintained content source; Sites uses a separately bound publication repository. **Merging the app PR does not publish website edits.**

Use Sites to obtain a short-lived source repository credential for this project, synchronize only this directory's source/output, package the exact pushed commit, save a version and publish. Credentials belong in memory/stdin, never files or logs. Verify `/privacy/` anonymously. Initial verified publication: version 2, 28 November 2026.

Nin can alternatively serve `dist/` on a Veea/BluLeap HTTPS origin. Links are root-relative: use a dedicated origin or adjust for a subpath. After verification, update `VEEA_PRIVACY_POLICY_URL` and App Store Connect's Privacy/Support URLs together. No custom domain or DNS has been changed.

Confirm actual production providers, retention, legal registration, support mailbox and age audience before App Store submission. The public wording avoids deletion/backup SLAs that have not been verified. Update it when sync, tutor, SDKs or payment behavior changes.
