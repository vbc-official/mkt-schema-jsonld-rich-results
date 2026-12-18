# Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Kho độc lập:** `vbc-official/mkt-schema-jsonld-rich-results` | **Giấy phép:** MIT

Thiết kế, sinh mã và kiểm chuẩn dữ liệu có cấu trúc Schema.org định dạng JSON-LD giúp Google hiểu đúng thực thể (Entity) của website và hiển thị Rich Results (sao đánh giá, giá bán, FAQ, Breadcrumb, Sự kiện) tăng tỷ lệ nhấp CTR.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Website thương mại điện tử, tin tức, dịch vụ địa phương hoặc khóa học muốn nổi bật trên trang kết quả tìm kiếm Google.
- Doanh nghiệp muốn xây dựng Knowledge Graph (Thực thể thương hiệu, Tác giả chuyên gia) hỗ trợ E-E-A-T và tìm kiếm AI.
- Google Search Console báo lỗi hoặc cảnh báo đỏ/vàng ở mục Enhancements / Unparsable structured data.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mkt-schema-jsonld-rich-results` để thực hiện: Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Đặc tả Schema.org (phiên bản hiện hành) và chuẩn JSON-LD (khuyến nghị chính thức của Google).
- Google Search Central - Structured Data Policies (tính trung thực: dữ liệu trong Schema bắt buộc phải hiển thị công khai cho người dùng trên trang).
- Quy định mới của Google về Rich Results (giới hạn FAQPage, HowTo và yêu cầu chặt chẽ cho Product/Merchant Center).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại trang cần gắn Schema** | Trang chủ, Trang bài viết/Blog, Trang sản phẩm, Trang dịch vụ, Trang địa điểm (Local), Trang giới thiệu tác giả. |
| **Thông tin thực thể chính xác** | Tên doanh nghiệp, Logo URL, Hotline, Địa chỉ, Mạng xã hội (sameAs), thông tin tác giả, giá, tồn kho, đánh giá thật. |
| **Cách thức triển khai** | Gắn trực tiếp qua code (HTML/Next.js/React), plugin SEO (RankMath/Yoast) hoặc Google Tag Manager. |
| **Hiện trạng lỗi Schema (nếu có)** | Ảnh chụp hoặc thông báo lỗi từ Google Rich Results Test / mục Enhancements trong Search Console. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại trang cần gắn Schema": "<Trang chủ, Trang bài viết/Blog, Trang sản phẩm, >",
  "Thông tin thực thể chính xác": "<Tên doanh nghiệp, Logo URL, Hotline, Địa chỉ, Mạ>",
  "Cách thức triển khai": "<Gắn trực tiếp qua code (HTML/Next.js/React), plu>",
  "Hiện trạng lỗi Schema (nếu có)": "<Ảnh chụp hoặc thông báo lỗi từ Google Rich Resul>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Ánh xạ loại trang với Schema Type phù hợp
  - Xác định Schema nền tảng toàn trang: Organization / LocalBusiness + WebSite (SearchAction) và BreadcrumbList.
  - Chọn Schema chuyên biệt theo loại trang: Article/BlogPosting (bài viết), Product + Offer + AggregateRating (sản phẩm), Course, Event, JobPosting hoặc Person (tác giả).

### Bước 2: Thiết kế liên kết thực thể lồng nhau (@id Graph)
  - Sử dụng thuộc tính `@id` chuẩn hóa (ví dụ: `https://domain.com/#organization`, `https://domain.com/#website`) để kết nối các thực thể thành một đồ thị thống nhất thay vì các đoạn JSON rời rạc.
  - Liên kết trường `author` trong Article tới thực thể `Person` (kèm chức danh, `sameAs` LinkedIn/hồ sơ chuyên môn) và `publisher` tới `Organization`.

### Bước 3: Sinh mã JSON-LD chuẩn cú pháp và kiểm tra đối chiếu nội dung
  - Điền đầy đủ các trường Bắt buộc (Required) và Khuyến nghị (Recommended) theo tài liệu Google Rich Results.
  - Đối chiếu 100% giá trị trong JSON-LD (giá, khuyến mãi, số sao đánh giá, ngày đăng) phải khớp chính xác với nội dung hiển thị cho người dùng trên trang.

### Bước 4: Kiểm thử bằng công cụ xác thực chính thức
  - Chạy mã qua Google Rich Results Test để đảm bảo đủ điều kiện hiển thị Rich Results và không có lỗi đỏ.
  - Chạy qua Schema Markup Validator (validator.schema.org) để kiểm tra lỗi cú pháp JSON và cấu trúc đồ thị.

### Bước 5: Hướng dẫn gắn mã và giám sát trên Search Console
  - Cung cấp hướng dẫn nhúng thẻ `<script type="application/ld+json">` vào `<head>` hoặc cấu hình biến động theo trang.
  - Thiết lập lịch kiểm tra mục Enhancements trên Google Search Console sau 7-14 ngày triển khai.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc Vàng Google Structured Data: Không đánh dấu (markup) nội dung ẩn, đánh giá giả mạo hoặc thông tin không có mặt trên giao diện trang web.
- Quy tắc Định danh `@id`: Mọi thực thể dùng lại nhiều lần (Organization, Person) phải có `@id` duy nhất dạng URI gắn mảnh (#organization) để Google hợp nhất thực thể.
- Quy tắc Giá & Tiền tệ Việt Nam: Trong `Offer`, `price` là số nguyên không dấu phân cách hàng nghìn (ví dụ: `590000`), `priceCurrency` là `VND`.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Gắn Schema `AggregateRating` (sao đánh giá) cho trang chủ hoặc bài viết dịch vụ tự chấm điểm, dễ bị Google phạt tác vụ thủ công (Spammy Structured Markup).
- [!] Gắn trùng lặp 2-3 đoạn Schema `Product` hoặc `Article` khác nhau do vừa bật plugin SEO vừa dán code tay.
- [!] Sai cú pháp JSON (thiếu dấu phẩy, thừa dấu ngoặc, lỗi xuống dòng trong chuỗi mô tả) khiến toàn bộ khối JSON-LD bị vô hiệu hóa.

### Checklist đầu ra bắt buộc
- [ ] Bảng quy hoạch Schema Map cho toàn bộ cấu trúc website.
- [ ] Mã nguồn JSON-LD hoàn chỉnh, sạch cú pháp cho từng loại trang yêu cầu.
- [ ] Checklist đối chiếu các trường dữ liệu động (giá, tồn kho, ngày cập nhật, tác giả) với giao diện hiển thị.
- [ ] Hướng dẫn kiểm thử bằng Rich Results Test và theo dõi trên Google Search Console.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mkt-schema-jsonld-rich-results.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mkt-schema-jsonld-rich-results` (Windows) hoặc `~/.gemini/config/plugins/mkt-schema-jsonld-rich-results` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mkt-schema-jsonld-rich-results/` vào `.agents/skills/mkt-schema-jsonld-rich-results` hoặc `.claude/skills/mkt-schema-jsonld-rich-results`.

### Cấu trúc tệp trong Repository
```text
mkt-schema-jsonld-rich-results/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mkt-schema-jsonld-rich-results/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
