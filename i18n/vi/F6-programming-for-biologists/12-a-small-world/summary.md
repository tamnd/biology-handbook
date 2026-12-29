---
title: Tóm tắt
source: content/F6-programming-for-biologists/12-a-small-world/summary.md
source_hash: "95de6b47"
translator: agent:f6-ch12
reviewed_by: ""
---

- Trong một automat tế bào, trạng thái tiếp theo của một chỗ đến từ một quy tắc, và quy tắc ấy nhìn vào chỗ đó cùng các hàng xóm của nó (@sec:a-rule-for-one-square).
- Một lưới ô là một slice gồm các hàng. Ở mỗi bước, chương trình đọc lưới cũ và viết một lưới mới. Tàu lượn di chuyển, dù không ô nào di chuyển (@sec:gliders-on-the-grid).
- Trong một mô hình dựa trên tác tử, mỗi tác tử mang trạng thái của riêng nó và hành động đối với những gì ở gần nó (@sec:agents-that-walk-and-eat).
- Khi mỗi bản sao mới của một gene đến từ một bản cũ được lấy ngẫu nhiên, tỉ lệ của một biến thể trung tính trôi đi. Trung bình của nó trên nhiều quần thể ở lại $k/m$, và cuối cùng mỗi quần thể chỉ còn một biến thể (@sec:a-gene-in-a-small-world).
- Thứ tự của một vòng lặp và thời điểm của một thay đổi cũng là quy tắc. Để tìm ra chúng, hãy xoay thế giới, đổi chỗ, và so với một trường hợp bạn đã biết (@sec:the-rule-you-did-not-mean).
- Một thế giới trông giống sự sống đã qua một phép thử. Hãy viết ra những gì bạn đã bỏ ra ngoài, dùng nhiều số mầm, và tìm một con số có thể cho thấy các quy tắc là sai (@sec:what-a-small-world-can-tell).
- Kích thước của một thế giới phải hợp với câu hỏi (@sec:small-world-across-scales).

Bây giờ bạn có thể viết một thế giới có các chỗ, các tác tử và sự ngẫu nhiên. Cho chương trình cột mốc của phần này, hãy lấy từ đây một điều: in số mầm bên cạnh kết quả. @fig:f6-12-summary đặt chương lên một bức tranh.

::: figure fig:f6-12-summary {fig=f6-12-summary width=1 alt="Sáu hình trong một vòng mũi tên: một ô với các hàng xóm, một hàng trở thành một cột, một con xúc xắc với các hàng vòng tròn, hai đường gồ ghề theo thời gian, một hình đúng và một hình lệch, và một mảng vảy sáu cạnh. Mũi tên cuối dẫn về hình đầu tiên."}
Từ một quy tắc tới một phát biểu về sự sống, rồi quay lại. Hãy che các chữ và nói mỗi bước đề phòng điều gì.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| automat tế bào | @sec:a-rule-for-one-square |
| phương thức | @sec:gliders-on-the-grid |
| mô hình dựa trên tác tử, tác tử | @sec:agents-that-walk-and-eat |
| biến thể trung tính, phiêu bạt di truyền, sự cố định (giải thích bằng lời) | @sec:a-gene-in-a-small-world |

## Kí hiệu

| Kí hiệu | Ý nghĩa |
| --- | --- |
| $m$ | số bản sao của một gene trong quần thể |
| $k$ | số bản sao thuộc biến thể |

## Nhớ lại

Gập sách lại và trả lời trên giấy.

::: check chk:f6-12-recall
1. Hãy nói quy tắc của Trò chơi sự sống trong hai câu.
2. Vì sao chương trình tạo một lưới mới ở mỗi bước?
3. Dấu sao trong `(s *snail)` làm gì?
4. Những con ốc bò để lại nhiều màu xanh hơn ước lượng. Giả định nào của ước lượng đã sai?
5. Một biến thể có 5 trong 20 bản sao và không tạo ra khác biệt. Tỉ lệ trung bình của nó ở thế hệ sau là bao nhiêu, và xác suất để cuối cùng chỉ còn lại nó là bao nhiêu?
6. Hãy nêu hai cách để tìm một quy tắc mà bạn không định viết.
7. Một thế giới trông giống sinh vật thật. Hãy nêu thêm một phép thử mà nó phải qua.
8. Làm sao để có một thứ tự ngẫu nhiên của 100 thứ, và làm sao để ngày mai có lại đúng thứ tự ấy? (Chương 11, Xúc xắc.)
9. Một map có khoá là tên các con vật. `for name := range counts` đi qua nó theo thứ tự nào? (Chương 5, Nhiều thứ cùng lúc.)
10. Tỉ lệ trong một mẫu khác gì với tỉ lệ trong cả quần thể? (Tập F4, Chương 7.)
:::
