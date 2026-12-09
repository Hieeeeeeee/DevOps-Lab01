# Lab 01 · Portfolio và DevOps end-to-end

Portfolio HTML chạy trên GitHub Pages. Workflow trên `main` chạy kiểm tra cấu trúc HTML, đóng gói trang tĩnh và triển khai artifact bằng Pages.

[Website](https://hieeeeeeee.github.io/DevOps-Lab01/) · [Lịch sử CI/CD](https://github.com/Hieeeeeeee/DevOps-Lab01/actions)

## Chạy local

```powershell
python scripts/check_site.py
Start-Process index.html
```

Workflow `.github/workflows/deploy.yml` dùng runner Ubuntu tiêu chuẩn. Job build chỉ cần đọc mã nguồn. Job deploy nhận `pages: write` và `id-token: write`, rồi xuất bản đúng artifact từ job build. Nguồn Pages của repo là **GitHub Actions**.

## So sánh hai quy trình

| Tiêu chí | Thủ công | Tự động với GitHub Actions |
|---|---|---|
| Thao tác xuất bản | Kiểm tra tại máy, tải tệp lên nơi phục vụ web, mở URL để đối chiếu | Push `main` để chạy kiểm tra, đóng gói và deploy |
| Thời gian | Phụ thuộc thao tác và tốc độ tải. Lab chưa đo một lần xuất bản thủ công tương đương | Xem thời lượng thực trên từng lượt chạy |
| Người thực hiện | Người phụ trách phát hành | Runner thực hiện sau khi nhận commit |
| Sai sót | Có thể quên tệp hoặc bỏ sót bước kiểm tra | Các bước được lặp nhất quán và dừng nếu kiểm tra HTML lỗi |
| Khôi phục | Tải lại bản tĩnh đã lưu | Revert commit lỗi và push để tự triển khai bản khôi phục |
| Xác nhận | Người phát hành mở URL và kiểm tra | Đọc trạng thái Actions và đối chiếu nội dung đã lên Pages |

```mermaid
flowchart LR
    A[Lên kế hoạch] --> B[Sửa HTML]
    B --> C[Commit và push main]
    C --> D[Kiểm tra và đóng gói]
    D --> E[Triển khai lên Pages]
    E --> F[Đối chiếu URL và Actions]
    F --> A
```

## Giải thích kết quả

1. CI/CD chạy lại các bước kiểm tra, đóng gói và xuất bản mỗi khi có commit trên `main`.
2. Khi bản mới có lỗi, dùng `git revert <sha>` để đưa thay đổi khôi phục qua cùng quy trình deploy và giữ lịch sử.
3. Quy trình giảm các thao tác tải tệp và kiểm tra bằng tay. Chưa có số đo của quy trình thủ công để tính phần trăm tiết kiệm. Thời lượng tự động tìm được trong mục Actions.
