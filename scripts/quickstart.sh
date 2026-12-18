#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="066"
SKILL_SLUG="hr-vocational-training-commitment"
REPO_URL="https://github.com/vbc-official/hr-vocational-training-commitment.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin khóa đào tạo" "Tên nghề/khóa học, cơ sở đào tạo, địa điểm, thời gian đào tạo (từ ngày đến ngày)."
  printf '  - %s: %s\n' "Chi tiết chi phí đào tạo hợp lệ" "Học phí, tài liệu, chi phí đi lại, ăn ở, lương giảng viên/vật tư tiêu hao và các chứng từ, hóa đơn chứng minh."
  printf '  - %s: %s\n' "Thời gian cam kết làm việc sau đào tạo" "Số tháng hoặc số năm NLĐ cam kết tiếp tục làm việc cho doanh nghiệp sau khi hoàn thành khóa học."
  printf '  - %s: %s\n' "Công thức khấu trừ/hoàn trả" "Nguyên tắc tính hoàn trả toàn bộ hay giảm trừ theo tỷ lệ thời gian đã phục vụ (pro-rata)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Mẫu Hợp đồng đào tạo nghề chuẩn Điều 62 BLLĐ 2019 (02 bản)."
  printf '%s\n' "2. [ ] Bảng kê chi phí đào tạo đính kèm hóa đơn chứng từ hợp lệ."
  printf '%s\n' "3. [ ] Bảng tính số tiền hoàn trả theo tỷ lệ thời gian còn lại (Pro-rata Calculator)."
  printf '%s\n' "4. [ ] Biên bản đối chiếu và thỏa thuận hoàn trả chi phí đào tạo khi nghỉ việc."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
