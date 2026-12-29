---
title: Bài tập
source: content/F6-programming-for-biologists/14-reading-python/exercises.md
source_hash: "fa2742b5"
translator: agent:f6-ch14
reviewed_by: ""
---

Một sao là bài ngắn, ba sao là một dự án nhỏ. Hãy viết dự đoán của bạn ra trước khi chạy bất cứ thứ gì. Các cuốn sổ và chương trình nằm trong những thư mục `c14...` của tập này. Những giá trị không lấy từ bảng chim cánh cụt hay từ một nghiên cứu được nêu tên là ví dụ với những con số bịa ra.

::: exercise exr:f6-14-three-orders {level=1 kind=computation}
Một cuốn sổ có ba ô: `x = 2`, rồi `x = x * 3`, rồi `print(x + 1)`. Lần nào bạn cũng bắt đầu từ một lần khởi động mới. Cuốn sổ in ra gì với thứ tự

1. ô 1, ô 2, ô 3;
2. ô 1, ô 2, ô 2, ô 3;
3. ô 1, ô 3, ô 2?

Trong trường hợp thứ ba, những số lượt chạy nào đứng cạnh ba ô?
:::

::: exercise exr:f6-14-from-python-to-go {level=1 kind=context}
Hãy nói bằng lời mỗi dòng làm gì. Rồi viết hai dòng đầu bằng Go.

1. `for mass in masses:`
2. `if mass > 3500 and mass < 4500:`
3. `masses.append(3250.0)`
4. `n = len(birds)`
5. `share = counts.get("G", 0) / n`
:::

::: exercise exr:f6-14-two-divisions {level=1 kind=computation}
Python cho gì với `7 / 2`, `7 // 2`, `6 / 2` và `-7 // 2`? Dấu `//` làm tròn xuống, đến số nguyên kế tiếp ở bên trái trên trục số. Go cho gì với `-7 / 2`? Một chương trình chia cây vào các ô đất, mười cây một ô, bằng `number // 10`. Ở đây có mối nguy nào không?
:::

::: exercise exr:f6-14-list-or-array {level=1 kind=computation}
`a = [1, 2]` là một danh sách, còn `b = np.array([1, 2])` là một mảng. `a * 3`, `b * 3`, `a + [3]` và `b + 3` cho gì?
:::

::: exercise exr:f6-14-read-the-letter {level=1 kind=context}
Một chương trình kết thúc với những dòng này. Chúng được gõ ở đây làm ví dụ và đã rút ngắn.

```text
  File "count.py", line 14, in <module>
    report(birds, "Gentoo ")
  File "count.py", line 9, in report
    print(name, birds[name])
KeyError: 'Gentoo '
```

1. Chuyện gì đã xảy ra, ở dòng nào, và dòng nào đã yêu cầu việc đó?
2. Từ điển `birds` có cái tên "Gentoo". Vì sao chương trình không tìm thấy nó?
3. Cùng chương trình ấy viết bằng Go thì đã làm gì?
:::

::: exercise exr:f6-14-share-of-heavy-birds {level=1 kind=computation}
`mass` là một mảng có các giá trị 3750, 3800, 3250, 5000 và 4100. `(mass > 4000).sum()` và `(mass > 4000).mean()` cho gì? Hãy viết một câu cho người đọc không biết Python, nói con số thứ hai nghĩa là gì.
:::

::: exercise exr:f6-14-margin {level=1 kind=context}
Bốn ô của một cuốn sổ mang các số 1, 4, 5 và 2, từ trên xuống dưới.

1. Hãy viết các ô theo thứ tự của lượt chạy cuối cùng của chúng.
2. Bạn nói được gì về lượt chạy số 3?
3. Ô cuối vẽ một đồ thị. Đồ thị có cho thấy những giá trị mà ô 2 và ô 3 trên trang làm ra không?
:::

::: exercise exr:f6-14-sample-codes {level=1 kind=data}
Một phòng thí nghiệm ghi một mã cạnh mỗi mẫu trong sáu mẫu: `Na`, `NA`, `null`, `none`, `None` và `n/a`. Mã nằm trong tệp `codes.csv`. `pandas` đọc tệp và in cột mã như sau, từ mẫu 1 đến mẫu 6: `Na`, `NaN`, `NaN`, `none`, `NaN`, `NaN`.

Những mã nào đã thành lỗ hổng? Các mẫu có natri mang mã Na, và các mẫu nucleic acid mang mã NA. Điều gì xảy ra với phép đếm số mẫu của mỗi mã? Hãy đưa ra hai cách sửa, một cách trong chương trình và một cách trong phòng thí nghiệm.
:::

::: exercise exr:f6-14-the-total {level=2 kind=computation}
Hàm `mean` của một người lạ có phần thân như sau. `mean([3, 6, 9])` cho `3.0`.

```python file=examples/F6/c14bases/total.py.txt region=mean
for value in values:
    total = 0
    total = total + value
return total / len(values)
```

1. Đi theo vòng lặp bằng một bảng: `value` và `total` sau mỗi lượt.
2. Dời một dòng để được số trung bình đúng. Nó đi sang trái bao xa?
3. Với những danh sách ba số nào thì hàm có lỗi tình cờ cho đúng số trung bình? Hãy viết ra một danh sách.
:::

::: exercise exr:f6-14-eight-of-a-hundred {level=2 kind=estimation}
Samuel và Mietchen chạy lại 10 388 cuốn sổ của các bài báo y học và sinh học. 1 203 cuốn chạy hết mà không có lỗi, và 879 cuốn cho lại đúng kết quả trên trang [@samuel2024].

1. Hãy viết cả hai thành tỉ lệ của 10 388. Trong những cuốn chạy đến hết, tỉ lệ nào cho cùng kết quả?
2. Một tờ báo viết: "Chín trong mười kết quả của sinh học là sai." Hãy đánh giá câu này.
:::

::: exercise exr:f6-14-by-species-and-sex {level=2 kind=data}
Hãy đổi chương trình `penguins.py` để nó xếp nhóm các con chim theo loài và giới tính. Tên các cột là `Species` và `Sex`, và `groupby` nhận được một danh sách. Lần chạy của chương trình đã đổi kết thúc như sau:

```text file=examples/F6/c14sol1/session.txt region=run
$ python3 sexes.py
                  count    mean
Species   Sex
Adelie    FEMALE     73  3368.8
          MALE       73  4043.5
Chinstrap FEMALE     34  3527.2
          MALE       34  3939.0
Gentoo    FEMALE     58  4679.7
          MALE       61  5484.8
```

1. Viết dòng đã đổi.
2. Cộng các số đếm. Trong 342 con chim, bao nhiêu con không có ở đó, và quy tắc nào đã loại chúng ra?
3. So các con số với bài tập về loài và giới tính ở Chương 7. Sự khớp nhau có cho thấy cả hai chương trình đều đúng không?
:::

::: exercise exr:f6-14-two-spreads {level=2 kind=computation}
`numpy` chia tổng các bình phương cho n, còn `pandas` chia cho n - 1. Độ lệch chuẩn thứ hai lớn gấp mấy lần độ lệch thứ nhất khi n = 3, và với 151 con chim cánh cụt Adélie? Từ n nào trở đi thì chênh lệch nhỏ hơn 1 phần trăm?
:::

::: exercise exr:f6-14-same-wrong-mean {level=2 kind=context}
Hai người bạn viết một báo cáo: "Chúng tôi đã tính khối lượng trung bình của 344 con chim cánh cụt bằng Go và bằng Python. Cả hai chương trình cho 4 177,3 g, vậy giá trị này đã được xác nhận." Hãy tìm ra lỗi bằng các con số của chương này. Hai người đã có thể so các chương trình của mình với cái gì?
:::

::: exercise exr:f6-14-shared-list {level=2 kind=context}
Một chương trình giữ các số đọc gốc và làm việc trên một bản sao:

`raw = [3900.0, 3950.0, 3400.0]`, rồi `work = raw`, rồi một vòng lặp trừ 150 ở mỗi chỗ của `work`.

1. Sau vòng lặp, trong `raw` có gì, và vì sao?
2. Trong Python, `raw[0:3]` tạo ra một danh sách mới. Điều này sửa chương trình như thế nào? Cùng bước ấy làm gì trong Go?
:::

::: exercise exr:f6-14-nights-of-a-machine {level=2 kind=estimation}
Một cái máy chạy lại 863 878 cuốn sổ, cuốn này sau cuốn kia. Hãy tính nửa phút cho mỗi cuốn. Nó cần bao nhiêu ngày? Bạn cần bao nhiêu máy để xong trong hai tuần?
:::

::: exercise exr:f6-14-nine-birds {level=2 kind=context}
Một trang có ba ô và nói rằng một con chim cánh cụt nặng `1200.0 g`:

```text file=examples/F6/c14notebook/session.txt region=gone-page
$ python3 cells.py page gone.ipynb
[1]  masses = [3750, 3800, 3250]  # g
[3]  total = sum(masses)
[4]  print(total / birds, "g for each bird")
     out: 1200.0 g for each bird
```

1. Khi ô cuối chạy, `birds` có giá trị nào?
2. Các số lượt chạy cho thấy thiếu một ô như thế nào?
3. Điều gì xảy ra khi bạn khởi động lại và chạy tất cả các ô? Điều này tốt hơn hay tệ hơn một con số sai?
:::

::: exercise exr:f6-14-page-of-the-stranger {level=2 kind=data}
Hãy làm hoạt động của @sec:trust-a-notebook-after-a-test trước, ít nhất là bằng bút chì. Sau khi khởi động lại rồi chạy tất cả, trang của người lạ ghi 343 con chim và `5035.1 g`.

1. Ô nào đã chạy hai lần, và mỗi lần thì chuyện gì xảy ra với bảng?
2. Dưới dòng chữ có "Gentoo" là con số `3733.1`. Nó thuộc về loài nào? Chuyện gì đã xảy ra với ô ấy?
3. Lần chạy mới cho `5035.1 g` với chim cánh cụt Gentoo, còn Chương 7 cho `5076.0 g`. Từ nào trong chương trình tạo ra khác biệt này?
4. Trang ghi 342 con chim, và đây là số đúng của những con chim có khối lượng. Vì sao nó đúng?
:::

::: exercise exr:f6-14-count-all-letters {level=3 kind=context}
Hãy viết một hàm Python `count_letters(sequence)` trả lại một từ điển có số đếm của từng chữ cái. Viết các bài kiểm thử trước khi viết hàm, bằng `assert`: một văn bản không có chữ nào, văn bản ATGCGC, và một văn bản có chữ N. Rồi dùng hàm để tính tỉ lệ của G và C trong những chữ cái là A, C, G hoặc T.
:::

::: exercise exr:f6-14-leaves-in-a-notebook {level=3 kind=data}
Hãy đo chiều dài của 20 chiếc lá rụng, mười chiếc từ mỗi cây trong hai cây, tính bằng mm. Làm một cuốn sổ cho chúng: các số đọc kèm đơn vị, một hàm, một ca kiểm thử làm bằng tay, hai số trung bình, và một câu về những chiếc lá. Rồi giấu một trong ba lỗi của @sec:cells-run-out-of-order vào một bản sao, và để một người bạn đi tìm. Nếu không có máy tính cài Jupyter, hãy viết các ô lên thẻ giấy, đánh số mỗi thẻ khi bạn "chạy" nó, và ghi bộ nhớ trên một tờ giấy.
:::
