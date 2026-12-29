---
title: Tóm tắt
source: content/F6-programming-for-biologists/16-leaving-a-trail/summary.md
source_hash: "52f74a26"
translator: agent:f6-ch16
reviewed_by: ""
---

- Trong 10 388 sổ tay tính toán đã công bố cài được đủ gói, 879 sổ cho lại cùng kết quả. Người lạ chạy chương trình của bạn có thể chính là bạn sau năm năm nữa (@sec:could-a-stranger-run-it).
- Quản lí phiên bản lưu mỗi phiên bản của một thư mục thành một *commit*, có ngày giờ, tác giả và một câu nói vì sao. Nhánh rẽ giữ một ý tưởng cho đến khi bạn biết nó có tốt không (@sec:a-tree-of-versions).
- Sửa lỗi là thêm một *commit* mới. Một bài kiểm thử không qua đến trước, rồi đến `git revert`, và lỗi ở lại trong câu chuyện. Việc bỏ 180 hàng không có con số đã biến 1 263 bản ghi thành 1 083 mà không báo lỗi nào (@sec:a-mistake-and-its-repair).
- `go.mod` và `go.sum` cố định các phiên bản, một giá trị băm niêm phong cái bảng, một ghi chép cho biết cái gì đã chạy, và tích hợp liên tục chạy các bài kiểm thử trên một máy tính mới tinh (@sec:fix-the-versions).
- Không có giấy phép nghĩa là không ai khác được sao chép hay sửa một tác phẩm. CC BY đòi lời ghi công, liên kết đến giấy phép và một lời về những gì bạn đã sửa. Trong 1 344 bản ghi chim sẻ, 1 263 bản ghi đi kèm giấy phép này (@sec:a-licence-for-code-and-data).
- Mã nguồn do máy viết được đối xử như mọi mã nguồn khác: một câu trả lời biết trước, đọc từng dòng, giữ giấy phép, và một câu nói rằng mình đã dùng nó (@sec:a-machine-that-writes-code).
- Dự án xong khi một bản sao cho cùng hình vẽ và `git status` không in gì (@sec:your-own-project-from-end-to-end).

@fig:f6-16-summary đặt cả chương lên một hình.

::: figure fig:f6-16-summary {fig=f6-16-summary width=1 alt="Một con chim sẻ và một máy tính hiện hình các cột đứng bên trái. Ở giữa, một gói hàng đựng một tờ mã nguồn, một cái bảng, một hàng phiên bản, một ổ khoá và một giấy phép. Bên phải, một máy tính khác hiện cùng các cột ấy, với một dấu đúng."}
Cả chương trong một hình. Hãy che các chữ lại và kể câu chuyện: những gì đi vào gói hàng, và làm sao bạn biết nó đến nơi còn nguyên vẹn?
:::

Giờ bạn đã viết được một chương trình trả lời một câu hỏi về sinh vật, và trao nó cho một người lạ cùng mọi thứ họ cần để kiểm tra bạn.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| quản lí phiên bản | @sec:a-tree-of-versions |
| commit | @sec:a-tree-of-versions |
| gói phụ thuộc | @sec:fix-the-versions |
| tích hợp liên tục | @sec:fix-the-versions |

## Nhớ lại

Hãy gấp sách lại và trả lời trên giấy. Những câu hỏi này đi lại cả tập và quay về Tập F4.

::: check chk:f6-16-recall
1. Trình biên dịch làm gì với văn bản mà bạn viết? (Chương 1.)
2. Vì sao một cái tên tốt như `massGrams` lại chứa đơn vị? (Chương 2.)
3. Một vòng lặp đi dọc 1 263 hàng bằng `range`. Thân của nó chạy bao nhiêu lần? (Chương 3.)
4. Một hàm nên làm gì khi nó không trả lời được? (Chương 4.)
5. Công cụ nào đếm các thứ theo tên: *slice* hay *map*? (Chương 5.)
6. Một bài kiểm thử không bao giờ chỉ ra được điều gì? (Chương 6.)
7. Vì sao bạn ghi lại hạt giống của một chương trình ngẫu nhiên? (Chương 11.)
8. Bạn đo 50 cặp đặc điểm và chỉ báo cáo cặp có p = 0,03. Sai ở đâu? (Tập F4, Chương 16.)
:::
