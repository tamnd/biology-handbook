---
title: Tin một cuốn sổ sau khi kiểm thử
source: content/F6-programming-for-biologists/14-reading-python/06-trust-a-notebook-after-a-test.md
source_hash: "fb9331cf"
translator: agent:f6-ch14
reviewed_by: ""
---

Trên đảo, bạn sẽ không ghi ngay số đọc đầu tiên của một chiếc cân lò xo mới. Bạn sẽ treo vào nó một khối lượng đã biết trước, một chai chứa một lít nước, và nhìn xem cân có chỉ 1 000 g không. Một cuốn sổ cũng đáng được như thế. Mục này làm cho trang sổ có ba con chim trở nên an toàn, rồi đổi một từ trong chương trình của một người lạ.

## Một chiếc hộp mới cho một thứ mới

Chỗ yếu của dải hình là một dòng: `mass = mass - 150`. Nó đọc một hộp rồi ghi vào chính hộp ấy, nên mỗi lượt chạy cho một thứ khác. Hãy cho kết quả một cái tên riêng, và rắc rối biến mất. `net = with_bag - 150` lần nào cũng bắt đầu từ các số đọc, và các số đọc không đổi. @fig:f6-14-new-box so sánh hai cách.

::: figure fig:f6-14-new-box {fig=f6-14-new-box width=1 alt="Khung a, một hàng bị ghi đè: mass đi từ 3900, 3950, 3400 đến 3750, 3800, 3250 sau một lượt chạy và đến 3600, 3650, 3100 sau hai lượt. Khung b, mỗi lần một hàng mới: hai mũi tên, chạy lần 1 và chạy lần 2, đi từ with_bag đến cùng một hàng net có 3750, 3800, 3250."}
Vì sao một cái tên mới lại giúp được. Ở (a), lượt thứ hai bắt đầu từ kết quả của lượt thứ nhất. Ở (b), lượt nào cũng bắt đầu từ các số đọc, nên chạy hai lần cho đúng điều mà chạy một lần cho.
:::

Đây là quy tắc của Chương 7, đừng bao giờ ghi vào tệp gốc, ở cỡ nhỏ. Các số đọc là dữ liệu gốc. Hãy để chúng như chúng đang có.

Đây lại là cả trang sổ. Phép trừ bây giờ là một hàm, có một kiểm thử ở dưới, và ô tạo ra `net` được cố ý chạy hai lần:

```text file=examples/F6/c14notebook/session.txt region=safe
$ python3 cells.py run safe.ipynb 1 2 3 4 4 5 2>/dev/null
[1]  import numpy as np
     with_bag = np.array([3900, 3950, 3400])  # g
[2]  def net_mass(readings, bag):
         """Masses without the bag, in g."""
         return readings - bag
[3]  assert net_mass(np.array([3900]), 150)[0] == 3750
[5]  net = net_mass(with_bag, 150)
[6]  print(net.mean(), "g")
     out: 3600.0 g
```

Ở lề có đúng khoảng nhảy từng khiến bạn nghi ngờ, vậy mà số trung bình vẫn là `3600.0 g`. Từ mới là `assert`. Đó là bài kiểm thử nhỏ nhất trong Python: nó không làm gì khi câu đứng sau nó đúng, và nó dừng chương trình với một `AssertionError` khi câu ấy sai. Ca kiểm thử ở đây là một con chim mà bạn tính nhẩm được: 3 900 - 150 = 3 750.

| Ô | Nó hứa điều gì với người đọc |
| --- | --- |
| 1 | các số đọc, có đơn vị, và về sau không ai đổi chúng |
| 2 | một việc, một cái tên, và thứ được trả lại |
| 3 | một ca làm bằng tay cho kết quả khớp |
| 4 | một cái tên mới cho một thứ mới |
| 5 | câu trả lời, có đơn vị |

## Khởi động lại, từ trên xuống dưới

Bài kiểm thử mạnh nhất cho một cuốn sổ chỉ tốn một cú nhấp. Trong các trình đơn của Jupyter có một lệnh khởi động lại *kernel* rồi chạy tất cả các ô. Nó xoá sạch bộ nhớ và chạy trang sổ từ trên xuống. Sau đó, trang sổ và bộ nhớ khớp nhau, vì chính trang sổ đã làm ra bộ nhớ. Adam Rule và các đồng nghiệp xếp việc này vào mười quy tắc đơn giản cho sổ tay tính toán: hãy làm nó đều đặn trong khi làm việc, và làm một lần nữa khi xong [@rule2019].

Bạn cũng có thể làm việc đó từ cửa sổ lệnh mà không mở trang sổ. Một công cụ của dự án Jupyter chạy một cuốn sổ từ một lần khởi động mới và ghi kết quả vào một tệp mới. Nó dừng khi một ô báo lỗi [@nbconvertdocs2026].

```text file=examples/F6/c14notebook/session.txt region=nbconvert
$ jupyter nbconvert --to notebook --execute strip.ipynb \
>     --output fresh 2>/dev/null
$ python3 cells.py page fresh.ipynb | tail -1
     out: 3600.0 g
```

Trang cũ ghi `3450.0 g`. Trang mới có số trung bình đúng, và trang cũ vẫn còn đó để so sánh. Nếu hai trang khác nhau, bạn đã biết thêm điều gì đó về trang sổ. Nếu chúng khớp nhau, bạn biết rằng chương trình trên trang cho ra con số trên trang. Bạn vẫn chưa biết chương trình có đúng không.

## Một thay đổi nhỏ

Hàm của đồng nghiệp đếm G và C. Một người bạn gửi cho bạn một đoạn DNA viết bằng chữ thường, `atgcgc`, như trong một số tệp. Hàm sẽ nói gì? Không chữ g thường nào bằng một chữ G hoa, nên số đếm vẫn là 0, và tỉ lệ là `0.0`. Không có lỗi nào, và một câu trả lời sai.

Bạn muốn sửa điều này. Trước hết hãy viết ra điều bạn mong đợi, dưới dạng một bài kiểm thử, và xem nó hỏng:

```python file=examples/F6/c14change/before.py.txt region=tests
assert gc_fraction("ATGCGC") == 4 / 6
assert gc_fraction("atgcgc") == 4 / 6
print("both cases agree")
```

```text file=examples/F6/c14change/session.txt region=before
$ python3 before.py
Traceback (most recent call last):
  File "/home/reader/change/before.py", line 12, in <module>
    assert gc_fraction("atgcgc") == 4 / 6
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

Tốt: bài kiểm thử thứ nhất đã qua, và bài thứ hai hỏng đúng ở chỗ nó phải hỏng. Bây giờ hãy đổi một dòng, dòng của vòng lặp. Nó trở thành `for letter in sequence.upper():`.

Chạy lại tệp, và nó in ra `both cases agree`.

`sequence.upper()` cho một bản sao của văn bản bằng chữ hoa. Bài kiểm thử thứ nhất vẫn qua, nên trường hợp cũ không bị hại. Đây là thứ tự cho mỗi thay đổi trong một chương trình không phải do bạn viết: một bài kiểm thử cho điều đang chạy đúng, một bài cho điều bạn muốn, một thay đổi, rồi chạy lại cả hai bài.

::: check chk:f6-14-the-letter-n
Máy viết N cho một chữ cái mà nó không đọc được. Hàm cho gì với `ATGCNN`? Đó có phải là tỉ lệ G và C mà một nhà sinh học muốn không? Hãy viết câu `assert` nói lên điều bạn muốn, và khoan viết phần sửa.
:::

## Khi hai chương trình khớp nhau

Chương trình Go của bạn và chương trình Python cho cùng ba số trung bình. Đây là một dấu hiệu mạnh: hai ngôn ngữ, hai thư viện, hai con người. Nhưng hãy nghĩ xem chúng có chung điều gì. Nếu cả hai đều đếm NA là 0, cả hai sẽ cho 4 177,3 g làm trung bình của mọi con chim, hoàn toàn khớp nhau, và cả hai đều sai. Hai chương trình khớp nhau loại trừ được một sơ suất ở một trong hai. Chúng không loại trừ được một ý nghĩ mà cả hai cùng có.

Vậy đây là một danh sách cho trang sổ của một người lạ. Nó vừa trên một tấm thẻ:

1. Đọc trang từ trên xuống dưới. Câu hỏi là gì, và các đơn vị là gì?
2. Nhìn các số lượt chạy. Có khoảng nhảy hay bước lùi nào không?
3. Tìm mỗi cái tên nhận giá trị mới từ chính giá trị cũ của nó.
4. Tìm chỗ các hàng bị loại ra, và những dòng chữ nào thành lỗ hổng.
5. Khởi động lại, chạy tất cả, và so các con số với những số trên trang.
6. Làm một ca bằng tay và đặt nó vào một câu `assert`.

## Kiểm tra trang sổ của một người lạ

::: lab lab:f6-14-check-a-stranger (Kiểm tra trang sổ của một người lạ) {kind=data data=penguins hazard=0 minutes=60 people=none}
*Câu hỏi.* Cuốn sổ `stranger.ipynb` nói rằng khối lượng trung bình của chim cánh cụt Gentoo (*Pygoscelis papua*) là `3733.1 g`. Điều này có đúng không, và nếu không thì con số ấy đã ra đời thế nào?

*Dự đoán của bạn.* Hãy cầm bút chì đọc trang sổ ở dưới các bước, trước khi chạy bất cứ thứ gì. Đánh dấu mỗi chỗ bạn không tin. Ghi ra bạn chờ sẽ tìm thấy bao nhiêu lỗi.

::: safety
Hoạt động này chỉ cần màn hình và bàn phím, không có gì nguy hiểm. Cuốn sổ đọc một tệp và không ghi tệp nào. Hãy làm việc trong một thư mục mới, và giữ một bản của cuốn sổ như lúc nhận được.
:::

*Bạn cần có.* Một cây bút chì và trang sổ dưới đây. Với các bước cần máy tính, bạn cần Python có Jupyter và pandas, thư mục `c14notebook` của chương này, và tệp `penguins-raw.csv` trong thư mục `data/F6/penguins/extract` của bộ sách này.

*Các bước.*

1. Đi qua trang sổ với danh sách sáu điểm, và điền cột "Trên giấy" của bảng.
2. Mở cuốn sổ, khởi động lại *kernel* và chạy tất cả các ô. Ghi lại cả hai con số.
3. Sửa trang sổ: một cái tên mới cho mỗi bảng mới, `dropna` cho những con chim không có khối lượng, và không dòng nào loại bỏ một hàng mà không có lí do.
4. Khởi động lại và chạy tất cả một lần nữa. So với kết quả ở @sec:the-penguin-table-in-pandas.

```text file=examples/F6/c14notebook/session.txt region=stranger-page
$ python3 cells.py page stranger.ipynb
[1]  import pandas as pd
     table = pd.read_csv("penguins-raw.csv")
[3]  table = table[1:]  # the first row holds the units
[4]  mass = table["Body Mass (g)"].fillna(0)
     print(len(mass), "birds")
     out: 342 birds
[5]  kind = table["Species"].str.startswith("Gentoo")
     print(round(mass[kind].mean(), 1), "g")
     out: 3733.1 g
```

| | Trên giấy | Trên trang sổ | Khởi động lại, chạy tất cả | Sau khi sửa |
| --- | --- | --- | --- | --- |
| Số chim | | 342 | | |
| Khối lượng trung bình (g) | | `3733.1` | | |

*Phân tích.* Với mỗi lỗi, hãy viết một câu: trên trang có gì, trong bộ nhớ đã xảy ra chuyện gì, và nó làm gì với con số. Trong bốn con số, hai số trên trang và hai số sau lần chạy lại đầu tiên, số nào đúng nhờ tình cờ?

*Điều gì có thể sai.* Lời chú thích ở ô thứ hai nói rằng hàng đầu tiên giữ các đơn vị. Hãy nhìn vào tệp trước khi tin điều đó. Cái máy không chạy lời chú thích, nên không có gì kiểm thử nó.

*Dọn dẹp.* Xoá những bản có con số sai, hoặc viết "sai, xem tệp đã sửa" vào ô đầu tiên của chúng.

*Tiếp theo.* Đưa trang sổ cho một người bạn chưa đọc chương này. Họ tìm ra những lỗi nào, và theo thứ tự nào?
:::

Phần bài tập trở lại với trang sổ này, và phần lời giải có lần chạy của trang đã sửa.
