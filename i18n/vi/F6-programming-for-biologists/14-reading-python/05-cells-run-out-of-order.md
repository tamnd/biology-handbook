---
title: Các ô chạy sai thứ tự
source: content/F6-programming-for-biologists/14-reading-python/05-cells-run-out-of-order.md
source_hash: "11da372e"
translator: agent:f6-ch14
reviewed_by: ""
---

Trở lại trang sổ của người lạ, có con chim cánh cụt trong túi và các số 1, 3 và 4 ở lề. Bây giờ bạn đọc được từng dòng:

- ô `[1]` tạo một mảng gồm ba số đọc, mang tên `mass`;
- ô `[3]` trừ 150 ở mỗi giá trị và cho kết quả mang lại cái tên cũ, `mass`;
- ô `[4]` in số trung bình, `3450.0 g`.

Bạn biết câu trả lời đúng từ tờ giấy: 3 600 g. Trang sổ cho ít hơn 150 g. Đó là một chiếc túi.

## Dải hình của một con số sai

Người viết đã làm gì? Lượt chạy số 2 không có trên trang. Một ô nào đó từng mang nó, rồi sau đó nhận một số mới. Hãy theo dõi bộ nhớ ở @fig:f6-14-stale-strip.

::: figure fig:f6-14-stale-strip {fig=f6-14-stale-strip width=1 alt="Bốn khung hình. Ô 1 chạy, và mass giữ 3900, 3950, 3400. Ô 2 chạy ở lượt số 2, và mass giữ 3750, 3800, 3250. Ô 2 chạy lại ở lượt số 3, và mass giữ 3600, 3650, 3100. Ô 3 chạy ở lượt số 4, in ra 3450.0 g, và để mass như cũ."}
Bốn lượt chạy, và mảng `mass` sau mỗi lượt. Ô có viền đỏ sẫm là ô đang chạy. Ô ở giữa đã chạy hai lần, và chiếc túi bị trừ hai lần.
:::

Người viết chạy ô ở giữa, có lẽ đi xem một thứ gì đó, quay lại, và chạy nó thêm một lần nữa. Mỗi lượt chạy lấy `mass` như nó đang có, trừ đi 150, và đặt kết quả trở lại dưới cái tên cũ. Sau lượt thứ hai, các con chim nhẹ hơn các số đọc 300 g. Số 2 biến mất khỏi trang khi ô nhận số mới của nó, số 3.

Không có gì trên trang là sai. Đọc từ trên xuống dưới, đó là một chương trình đúng cho một con số khác. Đây là cùng tệp ấy sau khi khởi động lại, với các ô chạy theo thứ tự chúng đứng:

```text file=examples/F6/c14notebook/session.txt region=strip-all
$ python3 cells.py run strip.ipynb all 2>/dev/null
[1]  import numpy as np
     mass = np.array([3900, 3950, 3400])  # g, bird and bag
[2]  mass = mass - 150  # take off the bag
[3]  print(mass.mean(), "g")
     out: 3600.0 g
```

`3600.0 g`, như trên giấy. Các số lượt chạy bây giờ là 1, 2 và 3, không có khoảng nhảy nào.

::: check chk:f6-14-three-times
Ai đó chạy ô đầu, rồi chạy ô ở giữa ba lần, rồi chạy ô cuối, tất cả từ một lần khởi động mới. Trên trang có những số lượt chạy nào, và số trung bình nào?
:::

## Một trang không để lại dấu vết

Một khoảng nhảy trong số lượt chạy là lời cảnh báo, và lần nào cũng đáng để nhìn kĩ. Nhưng các con số ấy không bắt được mọi lỗi. Đây là một trang khác với cùng những con chim:

```text file=examples/F6/c14notebook/session.txt region=stale-page
$ python3 cells.py page stale.ipynb
[1]  with_bag = [3900, 3950, 3400]  # g, bird and bag
[2]  bag = 250  # g
[3]  sum(with_bag) / len(with_bag) - bag
     out: 3600.0
```

Các số là 1, 2, 3, như phải có. Hãy làm phép tính bằng tay: 11 250 / 3 - 250 = 3 500. Trang sổ ghi `3600.0`. Sao lại thế?

Người viết đã cân lại chiếc túi, gõ 250 thay cho 150, và không chạy ô ấy. Chữ của một ô đổi khi bạn gõ. Số lượt chạy và kết quả chỉ đổi khi bạn chạy nó. Vậy trang sổ cho thấy một dòng chữ mới nằm trên một kết quả cũ. Hãy chạy từ trên xuống, và dòng cuối trở thành `3500.0`, đúng như dòng chữ nói.

Một ô có kết quả không còn thuộc về chữ của nó, trong tiếng Anh gọi là *stale*, nghĩa là cũ, thiu, như bánh mì để lâu. Có ba cách để có một trang sổ không khớp với chính nó:

1. Một ô đã chạy hai lần, và mỗi lượt đổi chính giá trị mà nó bắt đầu từ đó.
2. Một ô đã bị sửa và không được chạy lại.
3. Một ô đã chạy rồi bị xoá. Cái tên của nó sống tiếp trong bộ nhớ, và trang sổ không cho thấy tên ấy đến từ đâu.

Hai cách đầu bạn đã thấy. Một bài tập ở cuối chương có cách thứ ba.

## Chuyện này xảy ra thường đến đâu?

Nó xảy ra với cả những người cẩn thận. Một cuốn sổ mời bạn thử một điều, quay lại, sửa nó và thử lần nữa, và nó tốt chính ở việc ấy. Rắc rối bắt đầu khi trang giấy của một buổi chiều như thế được trao cho người khác như một kết quả.

João Felipe Pimentel và các đồng nghiệp lấy 1,4 triệu cuốn sổ từ trên mạng và để máy chạy lại những cuốn có thể thử được, tất cả là 863 878 cuốn. Khoảng 24 trong 100 cuốn chạy đến hết mà không có lỗi, và 4 trong 100 cuốn cho lại đúng kết quả trên trang [@pimentel2019]. @fig:f6-14-hundred-notebooks cho thấy điều đó nghĩa là gì với 100 cuốn sổ.

::: figure fig:f6-14-hundred-notebooks {fig=f6-14-hundred-notebooks width=0.94 alt="Một hình vuông gồm 100 trang nhỏ. 4 trang màu đen, cùng kết quả. 20 trang màu xám, chạy hết với kết quả khác. 76 trang màu trắng, dừng lại vì lỗi."}
Điều đã xảy ra với 100 cuốn sổ được chạy lại, làm tròn từ các tỉ lệ của một nghiên cứu trên 863 878 cuốn sổ [@pimentel2019].
:::

Thứ tự chạy là một lí do trong nhiều lí do. Trong cùng nghiên cứu ấy, giữa những cuốn sổ mà người ta đọc được thứ tự, khoảng 36 trong 100 cuốn có các ô không chạy từ trên xuống dưới [@pimentel2019]. Thường thì có một thứ khác bị thiếu, như một thư viện hay một tệp.

Sinh học không phải ngoại lệ. Sheeba Samuel và Daniel Mietchen tìm những cuốn sổ thuộc về các bài báo y học và sinh học. Họ cài đặt được những thứ mà 10 388 cuốn yêu cầu, và chạy lại các cuốn này. Trong 10 388 cuốn, 1 203 cuốn chạy không có lỗi, và 879 cuốn cho lại đúng kết quả cũ [@samuel2024]. Đó là khoảng 8 trong 100 cuốn. Phần lớn những cuốn khác dừng lại vì không có một thư viện hay một tệp dữ liệu.

Những con số này không nói rằng các kết quả còn lại là sai. Một cuốn sổ dừng lại vì thiếu tệp vẫn có thể giữ một con số đúng. Điều chúng nói là: với phần lớn những trang này, không ai có thể kiểm tra bằng cách chạy chúng.
