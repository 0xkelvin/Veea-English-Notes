# Veea English — bàn giao App Store cho Nin (28/11/2026)

Phạm vi: nhánh sửa từ `main` commit `39a4f66`, không bao gồm nhánh camera tutor. Mô hình Free/Pro và xử lý Sandbox/Production được giữ nguyên. Không xem kết quả local là bằng chứng build TestFlight 2.6.0 đã đạt.

## Điền thông tin công khai

| Trường | Giá trị |
| --- | --- |
| Pháp nhân | CÔNG TY TNHH BLULEAP |
| Tên tiếng Anh | BLULEAP COMPANY LIMITED |
| Thương hiệu | BluLeap AI |
| Mã số thuế | 0318971941 |
| Người đại diện | MAI QUỐC VIỆT |
| Địa chỉ đăng ký | Tầng 14, Tòa Nhà HM Town, 412 Nguyễn Thị Minh Khai, Phường Bàn Cờ, Thành phố Hồ Chí Minh, Việt Nam |
| Copyright đề xuất | 2026 BLULEAP COMPANY LIMITED |
| Liên hệ công khai | viet.mai@bluleap.ai |
| Privacy Policy URL | https://veea-english-support.airy-mars-3498.chatgpt.site/privacy/ |
| Support URL | https://veea-english-support.airy-mars-3498.chatgpt.site/support/ |
| Account deletion guide | https://veea-english-support.airy-mars-3498.chatgpt.site/delete-account/ |

Chủ sản phẩm cung cấp thương hiệu và trang đăng ký: <https://masothue.com/0318971941-cong-ty-tnhh-bluleap>. Đối chiếu tên/địa chỉ với giấy đăng ký và hồ sơ Apple; website BluLeap đang ghi địa chỉ khác. Email được đọc từ trang công khai <https://bluleap.ai/contact/>. Chưa kiểm thử nhận email. Không tự coi người đại diện là người trực App Review; không dùng số tổng đài trên trang tra cứu làm số hỗ trợ.

Các URL đã xuất bản công khai, có nội dung Việt–Anh, không cần đăng nhập. App mặc định dùng Privacy Policy URL/email trên; có thể ghi đè bằng `VEEA_PRIVACY_POLICY_URL` và `VEEA_SUPPORT_EMAIL`. Chưa thay DNS hoặc xuất bản tại `bluleap.ai`/`eng.veeaai.com`. Nguồn trang và cách cập nhật: `website/README.md`.

## Privacy Manifest đã sửa

- Runner: sửa tên loại API thành `NSPrivacyAccessedAPICategoryUserDefaults`; `CA92.1` cho UserDefaults riêng, `1C8F.1` cho truy cập App Group tương thích cũ.
- Khai báo dữ liệu luồng tùy chọn: Email Address, User ID, Purchase History, Customer Support, Photos/Videos (ảnh phản hồi), Search History (tra online). Chỉ App Functionality, không tracking. Dữ liệu support/ảnh có thể gắn người gửi; từ tra không gắn account ID bởi app. Cần đối chiếu với provider thực tế.
- Cả ba extension Screen Time có manifest riêng và Copy Bundle Resources. Chúng dùng JSON trong App Group, không tự gán lý do UserDefaults không sử dụng.
- Widget source có manifest cho `1C8F.1`, nhưng target vẫn bị tắt theo phạm vi first launch; không bật lại widget.
- Thông báo trong app thêm đơn vị vận hành, địa chỉ, Apple Vision OCR, quyền xóa và retention; bỏ câu cũ “This release is free.”, phản ánh mua/restore không bắt buộc đăng nhập.
- Thêm công cụ kiểm tra source và `.app`/`.xcarchive`; không cần credential:

```sh
python3 tool/check_privacy_manifests.py
python3 tool/check_privacy_manifests.py --app /absolute/path/to/Veea.xcarchive
```

Công cụ kiểm tra việc khai báo/copy manifest; không chứng minh Apple approval, chữ ký SDK, cấu hình production hoặc tính đầy đủ hành vi của mọi SDK. Xcode cần tạo Privacy Report từ archive cuối cùng để so với App Privacy.

## App Privacy — dự thảo để Nin đối chiếu

| Dữ liệu | Liên kết người dùng | Mục đích / điều kiện |
| --- | --- | --- |
| Email Address, User ID | Có | Tài khoản và xác minh tùy chọn; App Functionality |
| Purchase History | Có, trong luồng mua có đăng nhập | Xác minh mua; guest không gửi claim tới Go |
| Customer Support | Có thể | Chỉ khi người dùng gửi phản hồi/liên hệ |
| Photos/Videos | Có thể | Chỉ ảnh chủ động đính kèm hỗ trợ, không phải tự upload ảnh OCR |
| Search History | App không gắn account ID | Từ/cụm từ được chủ động tra online; provider nhận IP, cần xét chính sách của họ |
| Notebook, reviews, lựa chọn Screen Time | Local | Sync đang tắt; export/share và backup hệ điều hành do người dùng lựa chọn |
| IP, log, bản ghi bảo mật | Kiểm tra deployment | Chưa có bằng chứng cấu hình ingress, backup, crash/analytics của production |

iOS OCR hiện dùng Apple Vision trên thiết bị, không phải Google ML Kit. Archive unsigned đã kiểm tra có 12 manifest app/extension/plugin, không có ML Kit. Nếu Nin đổi dependency hoặc build flags phải kiểm tra lại. Phải xét app và đối tác, không chỉ câu trả lời trong manifest.

## Retention và điều khoản nhà cung cấp

- Google lookup hiện dùng endpoint `translate.googleapis.com/translate_a/single`, không phải Cloud Translation API có hợp đồng. Chưa xác nhận điều khoản thương mại và retention của endpoint này. Không áp cam kết của Cloud Translation cho nó.
- MyMemory dùng `/get`, không tự đóng góp `/set`; không suy diễn mọi truy vấn được công khai. Xác nhận quyền sử dụng/retention hoặc tắt provider chưa được duyệt trước khi nộp.
- Resend: công bố email/log 30 ngày trên Free/Pro/Scale và lưu dữ liệu tại Mỹ; backup có vòng đời riêng. Đối chiếu plan, DPA và cấu hình thật. <https://resend.com/security/gdpr>.
- Tài liệu dự án đặt mục tiêu purge account trong 24h, audit tối giản 180 ngày, deletion receipt 30 ngày, restoration ledger 90 ngày, backup/WAL tối đa 30 ngày và log 14 ngày. Code/local checks không xác nhận provider production đã thực thi. Chính sách công khai dùng tiêu chí mục đích lưu thay vì cam kết SLA chưa được đo.

## App Review notes — nội dung tiếng Anh đề xuất

Veea English is an offline vocabulary notebook and learning app. Notebook, bundled dictionary, Listen, Review, standalone Practice Rounds and custom lists are free. Optional Screen Time locking supports one app and one selected word on Free. A one-time non-consumable Pro purchase enables multiple apps and multiple selected words per unlock. Timers, disabling and removal remain free. Purchase and Restore Purchases do not require a Veea account.

1. Add words and try the learning features without an account or Screen Time permission.
2. Allow Screen Time, select one app and one word, complete a challenge and check timed access.
3. Test the purchase and signed-out Restore Purchases using Apple's review environment. Pro allows multiple selected apps/words.
4. Optional account flows use email verification. Supply the private demo credentials and an accessible verification-code workflow in App Store Connect; they are not contained in this public repository.
5. To delete: Settings → Account → Send email code to delete account → enter the fresh code → confirm → check completion status. The online account is deleted; the local notebook stays on this device. An Apple-managed purchase is not refunded or revoked by account deletion.

Nin: điền người liên hệ, email/số điện thoại trực review và cơ chế nhận code thực sự. Dùng tài khoản riêng cho kiểm thử xóa, không đưa mật khẩu/OTP vào GitHub. Giữ backend hoạt động khi Apple review.

## Phần Nin/chủ sản phẩm còn phải xác nhận

- App Review contact, demo account/inbox, nhận mã xác minh, gửi feedback/email thật.
- Trader/Non-Trader, độ tuổi/age rating, tên pháp lý, copyright và quyền phân phối dữ liệu từ điển. Dữ liệu CC BY-SA/CMU giữ attribution và licence; xem `website/dist/licenses/` và `docs/offline-vietnamese-dictionary.md`.
- Cấu hình production, log/backup/ledger custody, deletion lifecycle và điều khoản Google/MyMemory.
- Export Compliance: app source dùng HTTPS, Apple Keychain/OS services; không tự khai miễn trừ chỉ dựa source. Kiểm tra SDK/runtime cuối cùng và questionnaire. Chưa tự thêm `ITSAppUsesNonExemptEncryption=NO`.
- Signed TestFlight: Free 1 app/1 word; Pro multi; cancel/pending/restore/refund; Sandbox không cấp Production Premium; timed relock; xóa account và notebook được giữ.
- Entitlement Family Controls distribution cho Runner + ba extension, App Groups, giá 99.000đ, IAP non-consumable và số build mới. Source đang để version 2.5.0; đừng nhầm với build 2.6.0 đã upload bằng override.
- Accessibility: kiểm thử thật VoiceOver, chữ lớn, contrast, Reduce Motion trên các tác vụ chính trước khi đánh dấu hỗ trợ. Layout tests không thay thế full accessibility acceptance.
- Guideline 4.10: việc thu phí nhiều app locks có rủi ro vì Apple liệt kê Screen Time APIs trong hạn chế thương mại hóa. Không đổi wording để giấu giới hạn. Chưa có xác nhận của chủ sản phẩm; chấp nhận rủi ro không có nghĩa Apple chấp thuận. <https://developer.apple.com/app-store/review/guidelines/#monetizing-built-in-capabilities>.

## Bằng chứng kiểm tra của thay đổi này

- `flutter analyze`: toàn repo không báo lỗi sau khi chuẩn bị dependency của app/admin_console.
- 39 kiểm thử Flutter privacy/feedback/account-feedback đạt, bao gồm mở URL công khai mặc định và email tùy chọn; kiểm tra layout phone, landscape, dark mode và chữ lớn.
- `bash tool/test_native_screen_time.sh`: toàn bộ bộ kiểm thử Swift hiện có đạt (app locks, state, persistence, Free/Pro và payment policy).
- Kiểm tra source manifest đạt; ba negative checks từ chối loại API cũ sai, kiểu Boolean sai và mục đích rỗng.
- Build unsigned iOS release thành công; kiểm tra manifest ở root Runner và cả ba extension, đọc được 12 manifest app/extension/plugin. Đây là build local 2.5.0 theo source, không chứng nhận TestFlight 2.6.0.
- Website version 2 đã xuất bản công khai; `/privacy/`, `/support/`, `/delete-account/`, `/licenses/` trả HTTP 200 không cần đăng nhập. Đã kiểm tra nội dung Apple Vision và bố cục desktop/mobile.
- Hai ảnh iPad 13-inch thật, PNG 2064×2752, đã lưu tại `docs/app-store-assets/ipad-13-inch/`; dùng dữ liệu starter trên simulator riêng, không có dữ liệu khách hàng.

Không đổi production server, giá, tài khoản Apple hoặc nhánh camera tutor. Chưa upload TestFlight hoặc gửi App Review; các gate bên trên vẫn cần Nin/chủ sản phẩm thực hiện.
