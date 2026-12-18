#!/usr/bin/env python3
"""Python runner and input validator for mkt-schema-jsonld-rich-results."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
