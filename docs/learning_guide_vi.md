# Hướng dẫn tự học — Thơ | Middle → Senior Marketing Data Analyst

## Mục tiêu
Chứng minh năng lực SQL, Data Warehouse, Power BI sẵn có và mở rộng sang Growth/Product Analytics. Đây là dự án cá nhân giả lập, không phải dự án đã làm tại ngân hàng hoặc tại công ty khác.

## Buổi 1 (2 giờ) — Business & KPI
1. Đọc business_case.md, kpi_definitions.md. Phân biệt CAC và CPA; ROAS và MER; net revenue và contribution proxy.
2. Mở file raw, xác định grain từng bảng, khóa chính/ngoại. Vẽ lại sơ đồ star schema bằng giấy.
3. Tính tay: spend $100, 10 orders, 4 khách mua lần đầu, net revenue $500 → CPA $10, media CAC $25, ROAS 5x. Nếu có COGS $250 thì contribution proxy $150, chưa phải lợi nhuận ròng.
4. Giải thích tại sao ROAS không chứng minh hiệu quả tăng thêm của quảng cáo.

## Buổi 2 (3 giờ) — SQL & Data Quality
1. Giải nén ZIP. Chạy notebook 01 trên Colab: mở notebook từ tab Upload, bấm Run all, upload ZIP khi được hỏi. Nếu đã giải nén trong /content thì bỏ qua upload.
2. Đọc src/generate.py: seed cố định, tạo campaigns, sessions, orders; tiền dùng integer cents.
3. Đọc schema và từng CTE trong sql/02_views.sql. Thử GROUP BY date_key, campaign_id trên mỗi fact rồi mới join.
4. Kiểm tra reports/reconciliation.csv (3 delta = 0). Chạy unittest. Thử thêm bản ghi trùng PK trên bản sao, kiểm tra constraint.
5. Bài tập Middle: truy vấn top 3 paid campaign theo ROAS trong tháng 11. Bài Senior: thêm trailing 7-day CAC theo channel, dùng ratio of window sums; xác nhận ngày đầu là partial window.

## Buổi 3 (3 giờ) — Python & Business Insights
1. Mở notebook 02, dùng cùng ZIP hoặc cùng runtime. Chạy lần lượt các cell; so sánh pandas với SQL.
2. Đọc scorecard và funnel. Tính tỷ lệ rơi rụng từng bước, giải thích chênh lệch channel.
3. Xem cohort: tháng đầu = 100%, ô tháng tương lai để trống; không gọi đây là app retention.
4. Viết business memo 3 câu: observation → hypothesis → action/measurement. Không tự nhận causal lift hoặc kết quả doanh nghiệp thật.
5. Câu hỏi Senior: vì sao Brand Search ROAS cao chưa chắc xứng đáng tăng ngân sách? Nêu holdout, incrementality, saturation và guardrails.

## Buổi 4 (3 giờ) — Power BI
1. Import data/processed/campaign_daily.csv. Làm đúng type và relationship trong powerbi/dashboard_spec.md.
2. Tạo từng measure trong measures.dax; kiểm tra tổng số khớp executive_kpis.csv.
3. Dựng 3 page, date/channel slicers; lọc Email/Organic và kiểm tra Paid ROAS blank.
4. Chụp ảnh dashboard thật sau khi hoàn thành, thay preview nếu muốn; lưu PBIX trên máy riêng.

## Buổi 5 (1–2 giờ) — GitHub & interview
1. Tạo repo mới tên marketing-campaign-analytics trong tài khoản thodoan0208; giải nén, upload toàn bộ nội dung thư mục (không upload ZIP lồng).
2. Kiểm tra README, ảnh dashboard, notebook, data source và test results. Có thể dùng git init, git add ., git commit -m "Marketing analytics case study", git branch -M main, rồi git remote add origin với URL repository thực tế và git push -u origin main.
3. Học cách trình bày 90 giây: "I built a synthetic multi-channel marketing data warehouse, modeled separate fact grains, reconciled spend and revenue, and produced a campaign scorecard. I identified simulated acquisition and checkout inefficiencies and proposed controlled experiments. I did not claim causal lift."
4. Tự luyện: vì sao không AVG(ROAS)? Khi campaign spend=0 thì sao? Làm thế nào xử lý refund trễ, missing tracking, cross-device, attribution overlap, currency conversions?
5. CV bullet cá nhân sau khi tự chạy và hiểu: "Built a simulated marketing analytics portfolio using SQL, Python and BI measures; reconciled ad spend and order revenue, evaluated paid acquisition and session funnel metrics, and proposed controlled growth experiments."

## Phần mở rộng (không nằm trong bản đã kiểm thử)
GA4/BigQuery export; actual Power BI PBIX; dbt incremental models; platform APIs; randomized experiments; LTV cohort survival. Đừng đưa vào CV như dự án hoàn thành nếu chưa triển khai.
