# 学中文 · XueZhongWen V0.57

Ứng dụng học tiếng Trung offline bằng Python/Kivy, build Android bằng GitHub Actions.

## V0.57 — Chữ đa âm và Luyện Tập

- Chạm nhẹ vào từng chữ Hán để bật/tắt Pinyin như V0.56. Nhấn giữ khoảng nửa giây (có thể lâu hơn trong vùng cuộn) để mở bảng cách đọc, không thay đổi đáp án hoặc Pinyin đang hiện.
- Bảng hiển thị âm đọc đang dùng trong câu, những cách đọc đã biết, nghĩa tiếng Việt và ví dụ. Dữ liệu học biên soạn offline bao gồm 168 dạng chữ giản/phồn thể (152 dạng có nhiều cách đọc), 348 mục cách đọc và 815 cụm bổ sung ngữ cảnh. Các dạng giản/phồn thể phân biệt như 发 / 發 / 髮 được giữ riêng theo ý nghĩa.
- Ưu tiên Pinyin do bài học cung cấp; nếu không có, dùng cụm từ dài nhất trong bộ tra cơ sở + cụm bổ sung. Ví dụ 得走 (děi zǒu), 得到 (dé dào), 做得好 (zuò de hǎo), 还钱 (huán qián), 调试 (tiáo shì). Đây là nhận diện từ ghép offline, không phải mô hình hiểu mọi ngữ cảnh; có thể sai ở câu lạ, biến điệu hoặc tên riêng.
- Nếu chưa có mục đa âm cho chữ đang chọn, bảng vẫn cho biết Pinyin hiện tại và thông báo thiếu dữ liệu. Không khẳng định chữ đó chỉ có một cách đọc.
- Đổi toàn bộ nút **Luyện 6 câu** thành **Luyện Tập**; giữ nguyên số câu và cơ chế luyện tập. Dữ liệu từ vựng, ngữ pháp, nghe, tiến độ, package name và cấu hình ký không thay đổi.
- Cửa sổ tra cứu cách đọc là modal riêng, đóng bằng nút Đóng hoặc Back; không đóng cửa sổ đáp án phía sau.

## V0.56 — Pinyin trên từng chữ Hán

- Bỏ nút bao quanh cả câu. Chữ Hán hiển thị bình thường, mỗi chữ là một vùng chạm độc lập. Pinyin mặc định ẩn, chạm một chữ để hiện âm tiết có dấu đúng phía trên chữ đó; chạm lại để ẩn. Có thể mở nhiều chữ trong cùng câu.
- Khi câu dài xuống dòng, Pinyin và chữ Hán luôn nằm cùng một ô; dành sẵn không gian cho âm tiết, không xô lệch chữ khi bật/tắt.
- Áp dụng cho nội dung học đang sử dụng Pinyin từ V0.55: HSK, từ công ty điện tử, Flashcard, từ điển, ngữ pháp, câu hỏi và đáp án có chữ Hán, phát âm, lời thoại đã mở. Các đáp án lựa chọn, nút sắp xếp và điều hướng vẫn giữ chức năng cũ.
- Dùng Pinyin có sẵn nếu khớp số chữ; tách Pinyin viết liền theo âm tiết, ưu tiên ngữ cảnh cụm từ trong từ điển offline. Chữ hiếm chưa có ánh xạ hiển thị dấu ?; đa âm, biến điệu và dữ liệu phiên âm gốc có thể chưa chính xác trong mọi ngữ cảnh.
- Bỏ Nhập Excel / JSON và Tải JSON từ GitHub khỏi Ngữ pháp, đồng thời dừng cơ chế tự tải ngữ pháp đã cấu hình trước đây. Không xóa dữ liệu ngữ pháp đã lưu trên thiết bị hoặc tiến độ. Nếu chưa có dữ liệu ngữ pháp đã lưu, sử dụng assets/grammar.json. Chức năng khôi phục tiến độ và bộ từ Excel cá nhân vẫn giữ nguyên.
- Patch V0.56 tích lũy thay đổi từ V0.54/V0.55: chỉ mã nguồn, kiểm thử, cấu hình và bộ tra Pinyin, không ghi đè dữ liệu học. Không bổ sung phụ thuộc Python.

## V0.54 — Từ vựng HSK và công ty điện tử

- Mục **Từ vựng HSK**: giữ nguyên 5.429 mục HSK1–6, các bài, mã ID, kết quả và dữ liệu HSK.
- Mục **Từ vựng công ty điện tử**: 506 mục (470 mục từ vocab_new.json + 36 thuật ngữ PE/điện tử bổ sung), 11 nhóm chủ đề, 41 bài học, mỗi bài 10–15 mục.
- Mỗi mục có chữ Hán, phồn thể, Pinyin, nghĩa, Hán Việt, 3 ví dụ (1 gốc và 2 ví dụ mở rộng theo mẫu câu công việc có cụm từ được biên soạn), 15 câu kiểm tra viết/lựa chọn và 3 nguồn câu luyện đọc lại. Khi học chọn độc lập 5 dạng câu và 1 câu đọc lại.
- Chữ phồn thể thiếu được bổ sung bằng chuyển đổi chữ Hán; 470 mục gốc và 470 ví dụ gốc được bảo toàn, chỉ cắt khoảng trắng thừa ở Pinyin. Những mục phồn thể có nghĩa tương tự được giữ để học cách dùng từ của công ty Đài Loan.
- Chọn nút Luyện Tập, hoặc học cả bài; kết quả mở cửa sổ riêng như V0.53. Giữ chức năng Flashcard, từ điển, yêu thích, ôn theo lịch, điểm từng từ/bài, thống kê, viết chữ, sao lưu. Mục Phát âm có thêm chủ đề công ty điện tử.
- Trả lời viết bằng giản thể/phồn thể có thể được chấp nhận nếu khớp đáp án chuyển đổi đã lưu. Luyện nói chấm độ khớp chữ Hán, không chấm thanh điệu thực tế.
- Thi luyện HSK chỉ dùng dữ liệu HSK. Các gói luyện nghe HSK vẫn giữ nguyên.
- Bộ từ Excel/cá nhân trước đây được chuyển vào **Hồ sơ → Bộ từ Excel / cá nhân**, không xóa dữ liệu học mà người dùng đã nhập. Các bài học khác đã nhập (nếu có) vẫn truy cập được từ mục Từ vựng.

## Cây thư mục dữ liệu

```
assets/
  vocab/
    HSK1.json ... HSK6.json
    company.json
  vocab_index.json
  listening/HSK1.json ... HSK7-9.json
  listening_sentences/HSK1.json ... HSK7-9.json
  listening_dialogues.json
  grammar.json
  pinyin.json, PINYIN_DATA_LICENSE.txt, polyphonic.json
  vocab.json, sentences.json   # bộ mẫu cần cho chức năng Excel/cá nhân cũ
  NotoSansSC-Regular.otf, OFL.txt
  app_icon.png, startup.png, speaker.png, transparent.png
tests/fixtures/
  Grammar.xlsx, du_lieu_mau.xlsx
.github/workflows/build-apk.yml
```

`assets/vocab/company.json` là file dữ liệu công ty hoàn chỉnh; có thể chỉnh trực tiếp bằng UTF-8. ID bài có tiền tố COMPANY; mỗi từ có mã câu hỏi riêng, không trùng với HSK. `source_group` ghi nhóm nguồn (L01–L10, L11 bổ sung). Các câu được bổ sung là tài liệu học được biên soạn/generate theo mẫu, cần rà soát cách dùng thuật ngữ nội bộ khi áp dụng thực tế.

Sau khi chỉnh JSON, chạy `python vocab_repository.py` để tạo lại chỉ mục. GitHub Actions tự chạy lệnh này trước build. App chỉ đọc chỉ mục khi khởi động và tải đầy đủ bài tập theo gói người học chọn; cache giữ một gói tại một thời điểm.

## Cập nhật GitHub / lấy APK

1. Nếu repo đang chạy V0.54, V0.55 hoặc V0.56, ưu tiên giải nén bản patch V0.57 và chép nguyên cấu trúc vào gốc repo, thay file trùng tên. Không ghi đè dữ liệu học tự chỉnh sửa bằng bản đầy đủ. Với repo mới, dùng bản đầy đủ, gồm cả thư mục ẩn .github.
2. Nếu cập nhật bằng giao diện upload GitHub, các file bị loại bỏ bên dưới không tự biến mất; xóa đúng các đường dẫn cũ trong repo. Không xóa file HSK, font, dữ liệu nghe, ngữ pháp hoặc file tiến độ trên điện thoại.
3. Mở **Actions → Build Android APK → Run workflow**, chọn nhánh chứa V0.57.
4. Khi build thành công, tải artifact xuezhongwen-APK; giải nén để lấy APK. Nếu thất bại, tải Android-build-log để kiểm tra.
5. Cài cập nhật trên cùng thiết bị bằng APK có cùng khóa ký; không gỡ app nếu chưa sao lưu tiến độ. Package name/domain không thay đổi.

Chú ý: cấu hình hiện tại Android API 34, min API 24, arm64-v8a; TTS và micro sử dụng dịch vụ Android. Do môi trường hiện tại thiếu Kivy/Android, chưa chạy giao diện thật hoặc build APK trên GitHub. Đã chạy 98 kiểm thử Python thành công (gồm kiểm thử đa âm và thao tác nhấn giữ); kiểm thử UI cần Kivy và màn hình.

## Kiểm thử trên máy tính

```bash
python -m pip install -r requirements-desktop.txt
python vocab_repository.py
python -m unittest discover -s tests -v
python main.py
# Có Kivy và màn hình:
python tests/ui_smoke_v054.py
python tests/ui_smoke_v056.py
python tests/ui_smoke_v057.py
```

## File dọn bỏ khỏi bản V0.54

Các file dưới đây là hướng dẫn phiên bản cũ, ảnh chụp màn hình cũ hoặc logo không được tham chiếu bởi app. Bản V0.53 vẫn được giữ ở file ZIP riêng. Hai workbook mẫu chuyển sang tests/fixtures/ vì được dùng để kiểm thử, không cần đóng gói vào APK.

- `CAP_NHAT_GIAO_DIEN.md`
- `CAP_NHAT_HSK_CLASS.md`
- `GIAO_DIEN_MOI_V032.md`
- `GIAO_DIEN_MOI_V033.md`
- `HUONG_DAN_PHAT_AM_LUYEN_NGHE_V037.md`
- `HUONG_DAN_VIDEO_YOUTUBE_V035.md`
- `HUONG_DAN_YOUTUBE_TRONG_APP_V036.md`
- `NANG_CAP_V03.md`
- `NANG_CAP_V043.md`
- `NANG_CAP_V048.md`
- `NANG_CAP_V049.md`
- `NANG_CAP_V050.md`
- `NANG_CAP_V051.md`
- `NANG_CAP_V052.md`
- `NANG_CAP_V053.md`
- `SUA_LOI_NUT_LOA.md`
- `XUEZHONGWEN_V034.md`
- `assets/Grammar.xlsx`
- `assets/du_lieu_mau.xlsx`
- `assets/xuezhongwen_logo.png`
- `docs/01_vocabulary.png`
- `docs/02_result.png`
- `docs/03_sentence.png`
