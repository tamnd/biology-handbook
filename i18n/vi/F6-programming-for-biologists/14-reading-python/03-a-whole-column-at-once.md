---
title: Cả một cột cùng lúc
source: content/F6-programming-for-biologists/14-reading-python/03-a-whole-column-at-once.md
source_hash: "9868ee63"
translator: agent:f6-ch14
reviewed_by: ""
---

Bạn có ba con chim cánh cụt trên giấy, mỗi con một số đọc: 3 900 g, 3 950 g và 3 400 g. Chiếc túi nặng 150 g. Một người kiên nhẫn trừ nó ba lần. Một chương trình của Chương 5, Nhiều thứ cùng lúc, làm việc đó trong một vòng lặp, hộp này sau hộp kia. Nhưng nếu giải thích cho một người bạn, bạn sẽ chỉ nói một câu: "Trừ 150 ở cả cột."

Python có một thư viện mà ở đó chương trình trông giống câu nói này. Tên nó là `numpy`, và phần lớn Python dùng trong khoa học đứng trên nó [@harris2020]. Thư viện là một tập hợp các hàm do người khác viết, như các gói của Go. Dòng `import numpy as np` đưa nó vào và cho nó cái tên ngắn `np`.

```python file=examples/F6/c14column/column.py.txt region=column
import numpy as np

readings = [3900.0, 3950.0, 3400.0]  # g, bird and bag
with_bag = np.array(readings)
mass = with_bag - 150
print(mass)
print(mass > 3500)
print(mass[mass > 3500])
print(mass.mean())
```

```text file=examples/F6/c14column/session.txt region=column
$ python3 column.py
[3750. 3800. 3250.]
[ True  True False]
[3750. 3800.]
3600.0
```

`np.array(readings)` chép danh sách vào một *array* (mảng), một dãy hộp mà mọi hộp giữ cùng một kiểu giá trị. Rồi đến điều mới: `with_bag - 150`. Bên trái là một dãy ba hộp, bên phải là một số. Trên trang không có vòng lặp nào. Vòng lặp chạy bên trong thư viện, qua tất cả các hộp.

::: definition def:f6-14-array-operation (Phép toán trên cả mảng) {lean="none: a term of programming, not a statement of mathematics"}
Một **phép toán trên cả mảng** làm cùng một phép tính với từng giá trị của một mảng và đặt các kết quả vào một mảng mới, theo đúng thứ tự cũ.
:::

Mảng cũ `with_bag` vẫn như trước. @fig:f6-14-column đi theo các giá trị từ trên xuống dưới.

::: figure fig:f6-14-column {fig=f6-14-column width=0.86 alt="Bốn dãy hộp xếp dưới nhau. with_bag giữ 3900, 3950 và 3400. Từ mỗi hộp có một mũi tên ghi trừ 150 đi xuống mass, với 3750, 3800 và 3250. Các mũi tên ghi lớn hơn 3500 dẫn đến True, True và False. Dãy cuối, mass[mass > 3500], giữ 3750 và 3800, còn cột thứ ba bị bỏ ra."}
Bốn dãy, giữa hai dãy liền nhau là một phép toán. Các mũi tên đi thẳng xuống, hộp nào theo hộp ấy, và không giá trị nào nhìn sang bên cạnh.
:::

## Một câu hỏi cho từng giá trị

Hãy nhìn phép toán thứ hai, `mass > 3500`. Nó hỏi mỗi con chim cùng một câu, và các câu trả lời làm thành một mảng mới gồm `True` (đúng) và `False` (sai). Ở dòng sau, mảng này đứng giữa hai dấu ngoặc vuông: `mass[mass > 3500]` giữ lại những giá trị có câu trả lời là `True`. Hãy đọc là "những khối lượng mà khối lượng ấy lớn hơn 3 500".

Làm bằng tay: 3 750 lớn hơn 3 500, có. 3 800, có. 3 250, không. Hai con chim ở lại. Trong Go, cùng bước này là một vòng lặp với một `if` và một `append`, bốn hoặc năm dòng. Dòng Python không làm ít việc hơn. Nó chỉ giấu vòng lặp đi.

::: check chk:f6-14-which-birds
`mass[mass < 3800]` cho gì? Hãy làm bằng tay, từng hộp một, với ba khối lượng ở @fig:f6-14-column.
:::

## Đây là danh sách hay mảng?

Danh sách và mảng trông giống nhau trên trang, và với cùng một dấu chúng làm những việc khác nhau. Ở đây cả hai nhận cùng một lệnh, `* 2`:

```text file=examples/F6/c14column/session.txt region=twice
$ python3 twice.py
[3900.0, 3950.0, 3400.0, 3900.0, 3950.0, 3400.0]
[7800. 7900. 6800.]
```

Dòng kết quả thứ nhất là `readings * 2` với danh sách, và dòng thứ hai là phép đó với một mảng. Danh sách được đặt xuống hai lần, bản này sau bản kia: sáu giá trị. Mảng nhân đôi từng giá trị: ba giá trị. Không bên nào báo lỗi.

Với cái túi thì bạn may hơn. `readings - 150` với danh sách thường dừng lại ngay, và dòng cuối của lá thư là `TypeError: unsupported operand type(s) for -: 'list' and 'int'`.

Lá thư này nói: không có quy tắc nào cho một danh sách, một dấu trừ và một số nguyên. `int` là kiểu của 150. Vì vậy khi bạn đọc một dòng như `x * 2` trong chương trình của người lạ, hãy đi ngược lên trang và xem `x` được làm ra ở đâu. Ở đó có `np.array` hay một bảng không? Hay chỉ có dấu ngoặc vuông?

## Hai thư viện, hai câu trả lời

Bạn hỏi về độ trải rộng của ba con chim cánh cụt. Trung bình của 3 750 g, 3 800 g và 3 250 g là 3 600 g, và các khoảng lệch khỏi nó là 150, 200 và -350 g. Bình phương của chúng cộng lại được 185 000. Tập F4 chia cho n - 1 = 2 để có [[variance|phương sai]] của một mẫu: [[standard-deviation|độ lệch chuẩn]] là căn bậc hai của 92 500, tức 304,1 g.

Python có hai thư viện cho việc này, `numpy` và `pandas`, và mục tiếp theo nói về thư viện thứ hai. Hãy đưa cho cả hai cùng ba con chim, rồi cùng ba con chim ấy và một lỗ hổng:

```python file=examples/F6/c14column/spread.py.txt region=spread
import numpy as np
import pandas as pd

mass = np.array([3750.0, 3800.0, 3250.0])
print(round(mass.std(), 1), round(pd.Series(mass).std(), 1))

mass = np.array([3750.0, 3800.0, 3250.0, np.nan])
print(mass.mean(), pd.Series(mass).mean())
```

```text file=examples/F6/c14column/session.txt region=spread
$ python3 spread.py
248.3 304.1
nan 3600.0
```

Cặp thứ nhất không phải là lỗi của máy. `numpy` chia cho n = 3 trừ khi bạn viết `std(ddof=1)`, còn `pandas` chia cho n - 1 = 2 [@numpydocs2026; @pandasdocs2026]. Với 151 con chim sẽ không ai thấy khác biệt. Với ba con, nó là 56 g.

Cặp thứ hai là về một lỗ hổng. `np.nan` là một số thay cho "không phải là số". Trong `numpy`, lỗ hổng đi vào số trung bình, và số trung bình trở thành lỗ hổng. `pandas` bỏ lỗ hổng ra và lấy trung bình của ba giá trị kia [@pandasdocs2026]. Cách thứ nhất ồn ào, cách thứ hai lặng lẽ. Không cách nào cho bạn biết có bao nhiêu con chim đứng sau số trung bình, nên hãy hỏi cả con số ấy.

Cả hai câu trả lời đều đúng theo quy tắc riêng của chúng, và cả hai quy tắc đều có trong tài liệu của thư viện. Khi một người lạ viết `std`, câu hỏi của bạn là: `std` của ai?
