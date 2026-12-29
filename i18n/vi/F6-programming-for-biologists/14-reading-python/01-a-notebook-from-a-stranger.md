---
title: Cuốn sổ của một người lạ
source: content/F6-programming-for-biologists/14-reading-python/01-a-notebook-from-a-stranger.md
source_hash: "662271d2"
translator: agent:f6-ch14
reviewed_by: ""
---

Một con chim cánh cụt không đứng yên trên cân nhà bếp. Vì thế bạn cho nó vào một chiếc túi vải, treo túi vào cân lò xo, đọc cân, rồi thả chim đi. Chiếc cân cho thấy con chim và cái túi cộng lại. Ở đâu đó bạn phải trừ cái túi ra.

Đây là ba số đọc: 3 900 g, 3 950 g và 3 400 g. Chiếc túi rỗng nặng 150 g. Làm bằng tay, bạn cộng các số đọc, 3 900 + 3 950 + 3 400 = 11 250 g, rồi chia cho ba con chim, được 3 750 g. Sau đó bạn trừ cái túi, và khối lượng trung bình của một con chim là 3 600 g. Hãy nhớ con số này. Nó trở lại ở nhiều trang của chương.

Các số đọc và cái túi là bịa ra. Nhưng khi trừ cái túi, bạn được 3 750 g, 3 800 g và 3 250 g, và đó là ba khối lượng đầu tiên của bảng chim cánh cụt trong Chương 7, Tệp và bảng.

## Một trang giấy chạy được

Trên giấy, bạn sẽ viết các số đọc, phép tính và kết quả cái nọ dưới cái kia, kèm vài chữ về những con chim. Có một loại tệp làm đúng như thế và chạy được.

::: definition def:f6-14-computational-notebook (Sổ tay tính toán) {lean="none: a term of data handling, not a statement of mathematics"}
Một **sổ tay tính toán** là một tệp giữ chữ, các mẩu chương trình và kết quả của những mẩu ấy, cái nọ dưới cái kia. Bạn có thể chạy riêng từng mẩu, và kết quả của nó hiện ra ngay bên dưới.
:::

Tiếng Anh gọi một mẩu như thế là *cell*, và ở đây ta gọi là ô. Ô này không phải ô của một bảng, cũng không phải tế bào sống, dù tiếng Anh dùng cùng một từ. Nó là một khung trên trang, trong đó có vài dòng chương trình.

Đây là phép tính với cái túi, viết thành một cuốn sổ có ba ô. Trong sách này, một chương trình nhỏ in các cuốn sổ ra thành văn bản thuần: số của ô đứng trong ngoặc vuông, và chữ `out:` đánh dấu một kết quả.

```text file=examples/F6/c14notebook/session.txt region=weigh
$ python3 cells.py run weigh.ipynb 1 2 3 2>/dev/null
[1]  with_bag = [3900, 3950, 3400]  # g, bird and bag
[2]  bag = 150  # g
[3]  sum(with_bag) / len(with_bag) - bag
     out: 3600.0
```

Trong Python, một cái tên nhận giá trị bằng một dấu duy nhất, `=`, và không ai khai báo kiểu của giá trị. Dấu ngoặc vuông giữ một danh sách, dãy hộp mà Go gọi là *slice*. Dấu `#` mở đầu một lời chú thích, như `//` trong Go. `sum` cộng cả danh sách, và `len` đếm số hộp của nó. Ô cuối cùng không có lệnh in. Một cuốn sổ tự cho xem giá trị ở dòng cuối của ô.

## Trang sổ và Python đang chạy

Ô thứ ba lấy `bag` từ đâu? Nó không đọc ô thứ hai. Nó hỏi một chương trình chạy ở phía sau, tức là Python đang chạy. Mỗi lần bạn chạy một ô, chữ trong ô được gửi đến Python đang chạy. Chương trình này làm điều dòng chữ nói, giữ các tên trong bộ nhớ của nó, và gửi kết quả trở lại trang. @fig:f6-14-page-and-memory cho thấy hai phía ấy.

::: figure fig:f6-14-page-and-memory {fig=f6-14-page-and-memory width=1 alt="Bên trái là một trang có ba ô mang số từ 1 đến 3 và kết quả 3600.0. Bên phải là một khung, Python đang chạy, có dãy ba hộp with_bag giữ 3900, 3950 và 3400, và một hộp bag giữ 150. Mũi tên đi từ ô 1 và ô 2 đến các hộp, và một mũi tên trở lại chỗ kết quả."}
Hai thứ khác nhau. Trang sổ giữ chữ và kết quả. Python đang chạy giữ các giá trị. Ô thứ ba dùng các hộp ở bên phải, và không bao giờ nhìn vào trang.
:::

Con số trong ngoặc vuông là số lượt chạy. Python đang chạy đếm từng ô mà nó chạy, và viết số đếm cạnh ô. Một ô chưa từng chạy có ngoặc trống. Vậy số lượt chạy cho bạn biết các ô đã chạy theo thứ tự nào, còn trang sổ cho bạn biết chúng đứng theo thứ tự nào. Trong một cuốn sổ tốt, hai thứ tự này là một.

| Bạn làm gì | Python đang chạy làm gì | Trên trang có gì |
| --- | --- | --- |
| chạy ô 1 | tạo danh sách `with_bag` trong bộ nhớ | `[1]`, không có kết quả |
| chạy ô 2 | tạo hộp `bag` giữ 150 | `[2]`, không có kết quả |
| chạy ô 3 | cộng, chia và trừ 150 | `[3]` và `3600.0` |

Bây giờ hãy bắt đầu lại với bộ nhớ trống, chạy ô 1 rồi chạy ô 3. Bạn bỏ qua ô ở giữa.

```text file=examples/F6/c14notebook/session.txt region=weigh-early
$ python3 cells.py run weigh.ipynb 1 3 2>/dev/null
[1]  with_bag = [3900, 3950, 3400]  # g, bird and bag
[ ]  bag = 150  # g
[2]  sum(with_bag) / len(with_bag) - bag
     out: NameError: name 'bag' is not defined
```

`NameError` là một lá thư của cái máy, như ở Chương 1, Xin chào, tế bào. Python đang chạy không có hộp nào tên `bag`. Dòng `bag = 150` đứng trên trang, ngay trước mắt, cao hơn một ô. Điều đó không giúp gì, vì chưa ai chạy nó.

::: check chk:f6-14-next-morning
Bạn chạy ba ô, lưu cuốn sổ, tắt máy tính và về nhà. Sáng hôm sau bạn mở tệp ra. Bạn thấy gì dưới ô 3? Điều gì xảy ra nếu bạn chạy ô 3 trước tiên?
:::

## Mở một cuốn sổ như thế nào

Những cuốn sổ phổ biến nhất đến từ dự án Jupyter, và tên tệp của chúng kết thúc bằng `.ipynb`. Bên trong, một tệp như thế là văn bản thuần. Nó giữ chữ của từng ô, số lượt chạy và các kết quả, và nó không giữ bộ nhớ của Python đang chạy [@jupyterdocs2026].

Muốn chạy các cuốn sổ của chương này, bạn cần Python và một chương trình hiện được sổ. Python lấy ở `python.org`, ở đó có hướng dẫn cho từng loại máy tính. Trang `jupyter.org/install` cho phần còn lại, hai lệnh trong cửa sổ lệnh:

```text
pip install jupyterlab
jupyter lab
```

Lệnh thứ hai mở các cuốn sổ trong trình duyệt web của bạn. Chúng vẫn chạy trên chính máy tính của bạn. Một ô chạy khi bạn nhấn hai phím Shift và Enter cùng lúc. Jupyter gọi Python đang chạy là *kernel*, và bạn sẽ gặp từ này trong các trình đơn của nó. Các chương trình của chương này còn cần hai thư viện `numpy` và `pandas`, cũng lấy bằng `pip install` theo cách ấy.

Bạn cũng có thể đọc chương này mà không cài đặt gì. Mọi kết quả trên những trang này đều là thật. Chúng đến từ Python 3.13.18 với numpy 2.5.5 và pandas 3.1.2, còn các cuốn sổ chạy bằng ipykernel 7.4.0 và nbclient 0.11.0.

Một quy tắc trước khi mở tệp của người lạ: sổ tay tính toán là một chương trình, và một chương trình có thể xoá tệp. Đọc trang sổ thì an toàn. Trước khi chạy một ô, hãy đọc nó. Ba mục tiếp theo dạy bạn cách đọc.
