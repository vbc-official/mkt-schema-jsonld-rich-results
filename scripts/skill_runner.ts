import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "154",
  "slug": "mkt-schema-jsonld-rich-results",
  "title": "Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results",
  "description": "Thiết kế, sinh mã và kiểm chuẩn dữ liệu có cấu trúc Schema.org định dạng JSON-LD giúp Google hiểu đúng thực thể (Entity) của website và hiển thị Rich Results (sao đánh giá, giá bán, FAQ, Breadcrumb, Sự kiện) tăng tỷ lệ nhấp CTR.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại trang cần gắn Schema",
      "detail": "Trang chủ, Trang bài viết/Blog, Trang sản phẩm, Trang dịch vụ, Trang địa điểm (Local), Trang giới thiệu tác giả."
    },
    {
      "field": "Thông tin thực thể chính xác",
      "detail": "Tên doanh nghiệp, Logo URL, Hotline, Địa chỉ, Mạng xã hội (sameAs), thông tin tác giả, giá, tồn kho, đánh giá thật."
    },
    {
      "field": "Cách thức triển khai",
      "detail": "Gắn trực tiếp qua code (HTML/Next.js/React), plugin SEO (RankMath/Yoast) hoặc Google Tag Manager."
    },
    {
      "field": "Hiện trạng lỗi Schema (nếu có)",
      "detail": "Ảnh chụp hoặc thông báo lỗi từ Google Rich Results Test / mục Enhancements trong Search Console."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Ánh xạ loại trang với Schema Type phù hợp",
      "actions": [
        "Xác định Schema nền tảng toàn trang: Organization / LocalBusiness + WebSite (SearchAction) và BreadcrumbList.",
        "Chọn Schema chuyên biệt theo loại trang: Article/BlogPosting (bài viết), Product + Offer + AggregateRating (sản phẩm), Course, Event, JobPosting hoặc Person (tác giả)."
      ]
    },
    {
      "stepTitle": "Thiết kế liên kết thực thể lồng nhau (@id Graph)",
      "actions": [
        "Sử dụng thuộc tính `@id` chuẩn hóa (ví dụ: `https://domain.com/#organization`, `https://domain.com/#website`) để kết nối các thực thể thành một đồ thị thống nhất thay vì các đoạn JSON rời rạc.",
        "Liên kết trường `author` trong Article tới thực thể `Person` (kèm chức danh, `sameAs` LinkedIn/hồ sơ chuyên môn) và `publisher` tới `Organization`."
      ]
    },
    {
      "stepTitle": "Sinh mã JSON-LD chuẩn cú pháp và kiểm tra đối chiếu nội dung",
      "actions": [
        "Điền đầy đủ các trường Bắt buộc (Required) và Khuyến nghị (Recommended) theo tài liệu Google Rich Results.",
        "Đối chiếu 100% giá trị trong JSON-LD (giá, khuyến mãi, số sao đánh giá, ngày đăng) phải khớp chính xác với nội dung hiển thị cho người dùng trên trang."
      ]
    },
    {
      "stepTitle": "Kiểm thử bằng công cụ xác thực chính thức",
      "actions": [
        "Chạy mã qua Google Rich Results Test để đảm bảo đủ điều kiện hiển thị Rich Results và không có lỗi đỏ.",
        "Chạy qua Schema Markup Validator (validator.schema.org) để kiểm tra lỗi cú pháp JSON và cấu trúc đồ thị."
      ]
    },
    {
      "stepTitle": "Hướng dẫn gắn mã và giám sát trên Search Console",
      "actions": [
        "Cung cấp hướng dẫn nhúng thẻ `<script type=\"application/ld+json\">` vào `<head>` hoặc cấu hình biến động theo trang.",
        "Thiết lập lịch kiểm tra mục Enhancements trên Google Search Console sau 7-14 ngày triển khai."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc Vàng Google Structured Data: Không đánh dấu (markup) nội dung ẩn, đánh giá giả mạo hoặc thông tin không có mặt trên giao diện trang web.",
    "Quy tắc Định danh `@id`: Mọi thực thể dùng lại nhiều lần (Organization, Person) phải có `@id` duy nhất dạng URI gắn mảnh (#organization) để Google hợp nhất thực thể.",
    "Quy tắc Giá & Tiền tệ Việt Nam: Trong `Offer`, `price` là số nguyên không dấu phân cách hàng nghìn (ví dụ: `590000`), `priceCurrency` là `VND`."
  ],
  "pitfalls": [
    "Gắn Schema `AggregateRating` (sao đánh giá) cho trang chủ hoặc bài viết dịch vụ tự chấm điểm, dễ bị Google phạt tác vụ thủ công (Spammy Structured Markup).",
    "Gắn trùng lặp 2-3 đoạn Schema `Product` hoặc `Article` khác nhau do vừa bật plugin SEO vừa dán code tay.",
    "Sai cú pháp JSON (thiếu dấu phẩy, thừa dấu ngoặc, lỗi xuống dòng trong chuỗi mô tả) khiến toàn bộ khối JSON-LD bị vô hiệu hóa."
  ],
  "checklist": [
    "Bảng quy hoạch Schema Map cho toàn bộ cấu trúc website.",
    "Mã nguồn JSON-LD hoàn chỉnh, sạch cú pháp cho từng loại trang yêu cầu.",
    "Checklist đối chiếu các trường dữ liệu động (giá, tồn kho, ngày cập nhật, tác giả) với giao diện hiển thị.",
    "Hướng dẫn kiểm thử bằng Rich Results Test và theo dõi trên Google Search Console."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
