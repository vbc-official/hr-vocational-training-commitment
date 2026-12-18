# Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-vocational-training-commitment` | **Giấy phép:** MIT

Soạn thảo Hợp đồng đào tạo nghề chuẩn Điều 62 Bộ luật Lao động 2019 kèm điều khoản cam kết thời gian làm việc sau đào tạo và cơ chế bồi hoàn chi phí đào tạo hợp pháp khi nhân sự nghỉ việc sớm.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi doanh nghiệp tài trợ kinh phí cử nhân sự đi đào tạo chuyên môn, cấp chứng chỉ quốc tế, đào tạo ở nước ngoài hoặc đào tạo nghề nội bộ có chi phí cao.
- Khi nhân viên vi phạm cam kết thời gian làm việc sau đào tạo (đơn phương nghỉ việc sớm hoặc bị sa thải) và cần tính toán mức chi phí đào tạo phải hoàn trả.
- Khi rà soát lại bộ mẫu cam kết đào tạo hiện hành của doanh nghiệp để đảm bảo có đủ 6 nội dung bắt buộc và chứng từ chi phí hợp lệ trước Tòa án.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-vocational-training-commitment` để thực hiện: Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Lao động 2019 (Điều 61, Điều 62 về học nghề, tập nghề và Hợp đồng đào tạo nghề giữa NSDLĐ và NLĐ).
- Bộ luật Dân sự 2015 (nguyên tắc tự do thỏa thuận và bồi thường thiệt hại thực tế).
- Thực tiễn xét xử tranh chấp lao động của Tòa án nhân dân về điều kiện hiệu lực của cam kết hoàn trả chi phí đào tạo.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin khóa đào tạo** | Tên nghề/khóa học, cơ sở đào tạo, địa điểm, thời gian đào tạo (từ ngày đến ngày). |
| **Chi tiết chi phí đào tạo hợp lệ** | Học phí, tài liệu, chi phí đi lại, ăn ở, lương giảng viên/vật tư tiêu hao và các chứng từ, hóa đơn chứng minh. |
| **Thời gian cam kết làm việc sau đào tạo** | Số tháng hoặc số năm NLĐ cam kết tiếp tục làm việc cho doanh nghiệp sau khi hoàn thành khóa học. |
| **Công thức khấu trừ/hoàn trả** | Nguyên tắc tính hoàn trả toàn bộ hay giảm trừ theo tỷ lệ thời gian đã phục vụ (pro-rata). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin khóa đào tạo": "<Tên nghề/khóa học, cơ sở đào tạo, địa điểm, thời>",
  "Chi tiết chi phí đào tạo hợp lệ": "<Học phí, tài liệu, chi phí đi lại, ăn ở, lương g>",
  "Thời gian cam kết làm việc sau đào tạo": "<Số tháng hoặc số năm NLĐ cam kết tiếp tục làm vi>",
  "Công thức khấu trừ/hoàn trả": "<Nguyên tắc tính hoàn trả toàn bộ hay giảm trừ th>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện áp dụng Hợp đồng đào tạo nghề
  - Xác định khóa học là đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại bằng kinh phí của NSDLĐ (không áp dụng cho đào tạo hội nhập/đào tạo an toàn lao động bắt buộc do luật định).
  - Lưu ý: Nếu khóa đào tạo có chi phí từ nguồn ngân sách công ty tài trợ, bắt buộc phải lập thành Hợp đồng đào tạo nghề riêng hoặc phụ lục rõ ràng trước khi đi học.

### Bước 2: Soạn đủ 6 nội dung bắt buộc theo Khoản 2 Điều 62 BLLĐ
  - Ghi rõ: Nghề đào tạo; Địa điểm, thời gian và tiền lương trong thời gian đào tạo; Thời hạn cam kết phải làm việc sau khi được đào tạo; Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo; Trách nhiệm của NSDLĐ; Trách nhiệm của NLĐ.
  - Lập thành 02 bản, mỗi bên giữ 01 bản.

### Bước 3: Thiết kế công thức bồi hoàn chi phí minh bạch
  - Liệt kê rõ cấu phần Chi phí đào tạo có hóa đơn/chứng từ hợp lệ (tránh ghi con số ước lượng mơ hồ không chứng minh được khi ra tòa).
  - Áp dụng công thức hoàn trả theo tỷ lệ thời gian còn thiếu (Pro-rata): Số tiền hoàn trả = Tổng chi phí đào tạo x (Số tháng cam kết còn lại / Tổng số tháng cam kết).

### Bước 4: Thu thập và lưu giữ chứng từ chi phí đào tạo
  - Lưu trữ đầy đủ hóa đơn học phí, vé máy bay, chứng từ thanh toán không dùng tiền mặt, chứng chỉ hoàn thành khóa học của NLĐ.
  - Gửi bảng xác nhận tổng chi phí đào tạo thực tế cho NLĐ ký nhận sau khi kết thúc khóa học.

### Bước 5: Xử lý thu hồi chi phí khi NLĐ vi phạm cam kết
  - Xác định lỗi chấm dứt: NLĐ chỉ phải hoàn trả nếu vi phạm cam kết (tự ý nghỉ việc, đơn phương nghỉ trước hạn, bị sa thải), không bắt buộc hoàn trả nếu công ty cắt giảm nhân sự hoặc đơn phương trái luật.
  - Lưu ý: Không được tự ý cấn trừ toàn bộ 100% lương tháng cuối nếu không có thỏa thuận hoặc vi phạm giới hạn trừ lương 30% theo Điều 102 BLLĐ; nên lập biên bản thỏa thuận thanh toán/bồi hoàn riêng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Mức hoàn trả theo tỷ lệ (Pro-rata) = Tổng chi phí đào tạo hợp lệ x (Thời gian cam kết chưa thực hiện / Tổng thời gian cam kết).
- Chi phí đào tạo hợp lệ theo Khoản 3 Điều 62 BLLĐ 2019: Bao gồm các khoản chi có chứng từ hợp lệ về chi phí trả cho người dạy, tài liệu học tập, trường lớp, máy móc, thiết bị, vật liệu thực hành, các chi phí khác hỗ trợ cho người học và tiền lương, tiền đóng BHXH, BHYT, BHTN cho người học trong thời gian đi học (hoặc phần hỗ trợ nếu đi học nước ngoài).
- Nếu không có chứng từ chứng minh chi phí thực tế, Tòa án có thể bác yêu cầu đòi bồi hoàn.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ ghi một câu cam kết chung chung trong HĐLĐ hoặc thư mời nhận việc mà không ký Hợp đồng đào tạo nghề với đủ 6 nội dung luật định.
- [!] Đưa ra mức phạt vi phạm cam kết (ví dụ phạt gấp 2-3 lần học phí) thay vì chi phí đào tạo thực tế có chứng từ.
- [!] Giữ bằng cấp gốc hoặc tự ý giữ toàn bộ lương cuối kỳ của NLĐ khi phát sinh tranh chấp.

### Checklist đầu ra bắt buộc
- [ ] Mẫu Hợp đồng đào tạo nghề chuẩn Điều 62 BLLĐ 2019 (02 bản).
- [ ] Bảng kê chi phí đào tạo đính kèm hóa đơn chứng từ hợp lệ.
- [ ] Bảng tính số tiền hoàn trả theo tỷ lệ thời gian còn lại (Pro-rata Calculator).
- [ ] Biên bản đối chiếu và thỏa thuận hoàn trả chi phí đào tạo khi nghỉ việc.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-vocational-training-commitment.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-vocational-training-commitment` (Windows) hoặc `~/.gemini/config/plugins/hr-vocational-training-commitment` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-vocational-training-commitment/` vào `.agents/skills/hr-vocational-training-commitment` hoặc `.claude/skills/hr-vocational-training-commitment`.

### Cấu trúc tệp trong Repository
```text
hr-vocational-training-commitment/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-vocational-training-commitment/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
