---
title: Để lại dấu vết, những ý hiểu sai
source: content/F6-programming-for-biologists/16-leaving-a-trail/09-leaving-a-trail-wrong-ideas.md
source_hash: "98530a24"
translator: agent:f6-ch16
reviewed_by: ""
---

Mỗi ý dưới đây đều có một lí do hợp lí đằng sau. Hãy nói nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-16-git-is-a-backup (Git giữ cho công việc của tôi an toàn)
Nó giữ các phiên bản cũ, nên ta có cảm giác nó là một két sắt. Nhưng thư mục ẩn nằm trên cùng một đĩa với các tệp của bạn (@sec:a-tree-of-versions). Đĩa hỏng thì mất cả hai. Bản dự phòng là một bản nằm ở chỗ khác. Một bản sao tạo bằng `git clone` trên đĩa khác hoặc trên một trang lưu dự án có thể làm việc đó.
:::

::: misconception mis:f6-16-hide-the-mistake (Dự án sạch thì không để lộ lỗi nào)
Chúng ta được dạy phải nộp bài không có chỗ sửa. Trong một dấu vết, lỗi đã được sửa đáng giá hơn lỗi bị giấu: nó cho biết điều gì đã được thử, và bài kiểm thử bên cạnh ngăn người sau mắc lại (@sec:a-mistake-and-its-repair).
:::

::: misconception mis:f6-16-public-is-free (Nó ở trên mạng, nên tôi được dùng)
Bạn mở được nó, và việc ấy chỉ cho bạn biết có thế. Không có giấy phép thì nói chung không ai khác được sao chép hay sửa nó, còn có giấy phép thì có các điều kiện (@sec:a-licence-for-code-and-data). Hãy tìm giấy phép trước khi tải về, đừng để đến tối hôm trước ngày công bố.
:::

::: misconception mis:f6-16-same-is-right (Người lạ nhận được cùng con số, vậy là nó đúng)
Một chương trình có lỗi cho cùng một con số sai ở khắp nơi. Số trung bình 7,35 con chim hiện ra trên mọi máy tính (@sec:a-machine-that-writes-code). Cùng một kết quả nói rằng dấu vết tốt. Muốn biết sự thật, bạn cần một câu trả lời biết trước, một bài kiểm thử và thêm một lần nhìn lại câu hỏi.
:::
