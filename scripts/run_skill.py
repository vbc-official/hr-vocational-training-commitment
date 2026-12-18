#!/usr/bin/env python3
"""Python runner and input validator for hr-vocational-training-commitment."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "066",
  "slug": "hr-vocational-training-commitment",
  "title": "Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc",
  "description": "Soạn thảo Hợp đồng đào tạo nghề chuẩn Điều 62 Bộ luật Lao động 2019 kèm điều khoản cam kết thời gian làm việc sau đào tạo và cơ chế bồi hoàn chi phí đào tạo hợp pháp khi nhân sự nghỉ việc sớm.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin khóa đào tạo",
      "detail": "Tên nghề/khóa học, cơ sở đào tạo, địa điểm, thời gian đào tạo (từ ngày đến ngày)."
    },
    {
      "field": "Chi tiết chi phí đào tạo hợp lệ",
      "detail": "Học phí, tài liệu, chi phí đi lại, ăn ở, lương giảng viên/vật tư tiêu hao và các chứng từ, hóa đơn chứng minh."
    },
    {
      "field": "Thời gian cam kết làm việc sau đào tạo",
      "detail": "Số tháng hoặc số năm NLĐ cam kết tiếp tục làm việc cho doanh nghiệp sau khi hoàn thành khóa học."
    },
    {
      "field": "Công thức khấu trừ/hoàn trả",
      "detail": "Nguyên tắc tính hoàn trả toàn bộ hay giảm trừ theo tỷ lệ thời gian đã phục vụ (pro-rata)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện áp dụng Hợp đồng đào tạo nghề",
      "actions": [
        "Xác định khóa học là đào tạo nâng cao trình độ, kỹ năng nghề, đào tạo lại bằng kinh phí của NSDLĐ (không áp dụng cho đào tạo hội nhập/đào tạo an toàn lao động bắt buộc do luật định).",
        "Lưu ý: Nếu khóa đào tạo có chi phí từ nguồn ngân sách công ty tài trợ, bắt buộc phải lập thành Hợp đồng đào tạo nghề riêng hoặc phụ lục rõ ràng trước khi đi học."
      ]
    },
    {
      "stepTitle": "Soạn đủ 6 nội dung bắt buộc theo Khoản 2 Điều 62 BLLĐ",
      "actions": [
        "Ghi rõ: Nghề đào tạo; Địa điểm, thời gian và tiền lương trong thời gian đào tạo; Thời hạn cam kết phải làm việc sau khi được đào tạo; Chi phí đào tạo và trách nhiệm hoàn trả chi phí đào tạo; Trách nhiệm của NSDLĐ; Trách nhiệm của NLĐ.",
        "Lập thành 02 bản, mỗi bên giữ 01 bản."
      ]
    },
    {
      "stepTitle": "Thiết kế công thức bồi hoàn chi phí minh bạch",
      "actions": [
        "Liệt kê rõ cấu phần Chi phí đào tạo có hóa đơn/chứng từ hợp lệ (tránh ghi con số ước lượng mơ hồ không chứng minh được khi ra tòa).",
        "Áp dụng công thức hoàn trả theo tỷ lệ thời gian còn thiếu (Pro-rata): Số tiền hoàn trả = Tổng chi phí đào tạo x (Số tháng cam kết còn lại / Tổng số tháng cam kết)."
      ]
    },
    {
      "stepTitle": "Thu thập và lưu giữ chứng từ chi phí đào tạo",
      "actions": [
        "Lưu trữ đầy đủ hóa đơn học phí, vé máy bay, chứng từ thanh toán không dùng tiền mặt, chứng chỉ hoàn thành khóa học của NLĐ.",
        "Gửi bảng xác nhận tổng chi phí đào tạo thực tế cho NLĐ ký nhận sau khi kết thúc khóa học."
      ]
    },
    {
      "stepTitle": "Xử lý thu hồi chi phí khi NLĐ vi phạm cam kết",
      "actions": [
        "Xác định lỗi chấm dứt: NLĐ chỉ phải hoàn trả nếu vi phạm cam kết (tự ý nghỉ việc, đơn phương nghỉ trước hạn, bị sa thải), không bắt buộc hoàn trả nếu công ty cắt giảm nhân sự hoặc đơn phương trái luật.",
        "Lưu ý: Không được tự ý cấn trừ toàn bộ 100% lương tháng cuối nếu không có thỏa thuận hoặc vi phạm giới hạn trừ lương 30% theo Điều 102 BLLĐ; nên lập biên bản thỏa thuận thanh toán/bồi hoàn riêng."
      ]
    }
  ],
  "rules": [
    "Mức hoàn trả theo tỷ lệ (Pro-rata) = Tổng chi phí đào tạo hợp lệ x (Thời gian cam kết chưa thực hiện / Tổng thời gian cam kết).",
    "Chi phí đào tạo hợp lệ theo Khoản 3 Điều 62 BLLĐ 2019: Bao gồm các khoản chi có chứng từ hợp lệ về chi phí trả cho người dạy, tài liệu học tập, trường lớp, máy móc, thiết bị, vật liệu thực hành, các chi phí khác hỗ trợ cho người học và tiền lương, tiền đóng BHXH, BHYT, BHTN cho người học trong thời gian đi học (hoặc phần hỗ trợ nếu đi học nước ngoài).",
    "Nếu không có chứng từ chứng minh chi phí thực tế, Tòa án có thể bác yêu cầu đòi bồi hoàn."
  ],
  "pitfalls": [
    "Chỉ ghi một câu cam kết chung chung trong HĐLĐ hoặc thư mời nhận việc mà không ký Hợp đồng đào tạo nghề với đủ 6 nội dung luật định.",
    "Đưa ra mức phạt vi phạm cam kết (ví dụ phạt gấp 2-3 lần học phí) thay vì chi phí đào tạo thực tế có chứng từ.",
    "Giữ bằng cấp gốc hoặc tự ý giữ toàn bộ lương cuối kỳ của NLĐ khi phát sinh tranh chấp."
  ],
  "checklist": [
    "Mẫu Hợp đồng đào tạo nghề chuẩn Điều 62 BLLĐ 2019 (02 bản).",
    "Bảng kê chi phí đào tạo đính kèm hóa đơn chứng từ hợp lệ.",
    "Bảng tính số tiền hoàn trả theo tỷ lệ thời gian còn lại (Pro-rata Calculator).",
    "Biên bản đối chiếu và thỏa thuận hoàn trả chi phí đào tạo khi nghỉ việc."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
