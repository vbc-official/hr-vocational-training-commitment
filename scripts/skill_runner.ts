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
