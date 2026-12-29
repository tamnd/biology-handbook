---
title: Bảng chim cánh cụt trong pandas
source: content/F6-programming-for-biologists/14-reading-python/04-the-penguin-table-in-pandas.md
source_hash: "c8168879"
translator: agent:f6-ch14
reviewed_by: ""
---

Ở tổ số 2 trên đảo Torgersen, một con chim cánh cụt Adélie đã được cân còn bạn đời của nó thì không. Bạn đã gặp chúng ở Chương 7, Tệp và bảng. Ở đó chương trình Go của bạn đọc bảng, bỏ những con chim có lỗ hổng ra, và in khối lượng trung bình của mỗi loài. Nó dài khoảng 150 dòng, trong hai tệp. Một người ngồi ở bàn khác có cùng câu hỏi và cùng tệp ấy. Đây là những gì họ viết:

```python file=examples/F6/c14penguins/penguins.py.txt region=penguins
import numpy as np
import pandas as pd

FLIPPER = "Flipper Length (mm)"
MASS = "Body Mass (g)"

table = pd.read_csv("penguins-raw.csv")
birds = table.dropna(subset=[FLIPPER, MASS])
print(len(table), "rows,", len(birds), "birds")

kind = birds["Species"].str.split().str[0]
print(birds.groupby(kind)[MASS].agg(["count", "mean"]).round(1))

slope, start = np.polyfit(birds[FLIPPER], birds[MASS], 1)
print(f"{slope:.2f} g for each mm, start {start:.1f} g")
```

```text file=examples/F6/c14penguins/session.txt region=penguins
$ python3 penguins.py
344 rows, 342 birds
           count    mean
Species
Adelie       151  3700.7
Chinstrap     68  3733.1
Gentoo       123  5076.0
49.69 g for each mm, start -5780.8 g
```

Các số trung bình là các số của bạn: 3700,7, 3733,1 và 5076,0 g. Vậy hai chương trình làm cùng những bước như nhau. Bây giờ hãy tìm từng bước.

## Một bảng có những cái tên

`pandas` là một thư viện cho các bảng, và theo thói quen nó mang cái tên ngắn `pd` [@mckinney2010]. Dòng `pd.read_csv` mở tệp, đọc nó và tôn trọng các dấu ngoặc kép, rồi trả lại cả bảng.

::: definition def:f6-14-data-frame (Khung dữ liệu) {lean="none: a term of data handling, not a statement of mathematics"}
Một **khung dữ liệu** là một bảng trong bộ nhớ của một chương trình. Nó có các cột mang tên và dài bằng nhau, mỗi cột giữ một kiểu giá trị, và một hàng giữ những giá trị thuộc về nhau.
:::

Muốn nhìn thấy một bảng, hãy in những hàng đầu của nó. `head(4)` cho bốn hàng, ở đây với ba trong 17 cột:

```text file=examples/F6/c14penguins/session.txt region=look
$ python3 look.py
      Island  Body Mass (g)     Sex
0  Torgersen         3750.0    MALE
1  Torgersen         3800.0  FEMALE
2  Torgersen         3250.0  FEMALE
3  Torgersen            NaN     NaN
```

Các số ở bên trái, từ 0 đến 3, là tên của các hàng. `NaN` ở hàng cuối là bạn đời của con chim ở tổ số 2. Trong tệp, các ô của nó ghi NA, và `read_csv` biến chúng thành lỗ hổng. Vậy [[missing-value|giá trị khuyết]] được tìm ra trước khi bạn hỏi.

`table["Body Mass (g)"]` cho một cột, và với một cột bạn có thể làm những gì bạn đã làm với một mảng: trừ đi 150, so sánh, hỏi số trung bình. Khi có hai cái tên đứng trong ngoặc, như ở `birds[[FLIPPER, MASS]]`, bạn được một bảng có hai cột ấy.

## Bước cạnh bước

@fig:f6-14-table-steps đặt chương trình Go của bạn và chương trình Python cạnh nhau.

::: figure fig:f6-14-table-steps {fig=f6-14-table-steps width=1 alt="Năm bước nằm giữa một cột tên trong Go và một cột tên trong Python. readPenguins và read_csv: một bảng 344 hàng. skipped và dropna: 342 con chim. map và groupby: 151 hình tròn, 68 hình vuông, 123 hình tam giác. mean và mean: 3 701, 3 733 và 5 076 g. fitLine và polyfit: một đường thẳng qua các điểm, 49,69 g/mm."}
Một phép phân tích, hai ngôn ngữ. Các bước và các con số là như nhau, và mỗi ngôn ngữ có cái tên riêng cho một bước. Dữ liệu về chim cánh cụt ở quần đảo Palmer [@horst2020].
:::

| Dòng | Cái máy làm gì |
| --- | --- |
| `table.dropna(subset=[FLIPPER, MASS])` | tạo một bảng mới không có những hàng bị lỗ hổng ở một trong hai cột này |
| `birds["Species"].str.split().str[0]` | cắt mỗi cái tên dài ở các dấu cách và giữ từ đầu tiên, ví dụ `Adelie` |
| `birds.groupby(kind)[MASS]` | xếp các khối lượng vào các nhóm, mỗi từ trong `kind` một nhóm |
| `.agg(["count", "mean"])` | đếm các giá trị của mỗi nhóm và lấy trung bình của chúng |
| `.round(1)` | giữ một chữ số thập phân trong bảng được in |
| `np.polyfit(x, y, 1)` | tìm một đường thẳng bằng phương pháp [[least-squares]] và cho độ dốc, rồi cho điểm bắt đầu |
| `f"{slope:.2f} g"` | viết giá trị của `slope` với hai chữ số thập phân vào một văn bản, như `%.2f` trong Go |

Những dòng dài có dấu chấm được đọc từ trái sang phải, như một câu: lấy các con chim, xếp nhóm theo loài, nhìn vào khối lượng, đếm và lấy trung bình, làm tròn. Khi một dòng như thế quá nhiều cho một lần đọc, hãy cắt nó ở một dấu chấm và in nửa đầu ra. Đó là một cách đọc hợp lẽ cho bất cứ chương trình nào.

Dòng kết quả cuối cùng nói rằng một con chim có cánh chèo dài hơn 1 mm thì trung bình nặng hơn 49,69 g. [[regression-line|Đường hồi quy]] này đi qua cả ba loài gộp lại. Chương 15, Đọc R, hỏi xem một đường có đủ không.

::: check chk:f6-14-flipper
Bạn muốn chiều dài cánh chèo trung bình của mỗi loài thay cho khối lượng trung bình. Bạn đổi từ nào? Con số cạnh `Gentoo` sẽ vào khoảng bao nhiêu?
:::

## Điều chương trình ngắn không nói

Chương trình Go của bạn in hai ghi chú: dòng 5 và dòng 273 bị bỏ ra, và vì sao. Chương trình Python in 344 hàng và 342 con chim. Hai hàng đã đi mất, và người đọc phải tự làm phép trừ. Một người lạ không in cả hai con số thì giấu luôn cả điều này. `dropna` là một quyết định, và nó chỉ tốn một từ. Hãy tìm từ này trong mỗi chương trình bạn đọc.

Có một quyết định còn lặng lẽ hơn, vì không ai viết nó ra. Chim cánh cụt châu Phi (*Spheniscus demersus*) sinh sản ở bờ biển của Namibia và của Nam Phi [@parsons2016]. Hãy hình dung một tệp có bốn quần tụ chim, với những con số bịa ra. Hai quần tụ nằm ở Namibia, có 30 và 50 tổ, và hai ở Nam Phi, có 120 và 80 tổ. Tên nước đứng trong một cột dưới dạng mã hai chữ: ZA cho Nam Phi, và NA cho Namibia [@geonamescountries2026]. Mỗi nước có bao nhiêu tổ? Làm bằng tay: 80 và 200.

```python file=examples/F6/c14country/country.py.txt region=country
import pandas as pd

table = pd.read_csv("colonies.csv")
print(table.groupby("country")["nests"].sum())

table = pd.read_csv("colonies.csv", keep_default_na=False)
print(table.groupby("country")["nests"].sum())
```

```text file=examples/F6/c14country/session.txt region=country
$ python3 country.py
country
ZA    200
Name: nests, dtype: int64
country
NA     80
ZA    200
Name: nests, dtype: int64
```

Câu trả lời thứ nhất chỉ có một nước. `read_csv` coi dòng chữ NA là một lỗ hổng, cùng với 18 dòng chữ khác như `NULL`, `n/a` và ô trống, còn `groupby` thì bỏ ra những hàng mà tên nhóm là một lỗ hổng [@pandasdocs2026]. Namibia không có trong kết quả. Không có lỗi và không có lời cảnh báo nào. Với `keep_default_na=False`, các chữ vẫn là chữ, và nước ấy trở lại.

Ở cột khối lượng cơ thể, NA là một lỗ hổng và thư viện đã đúng. Ở cột tên nước, NA là một cái tên và thư viện đã sai. Không thư viện nào phân biệt được hai trường hợp, vì trong tệp cả hai đều là cùng hai chữ ấy. Một người hiểu về chim cánh cụt thì phân biệt được.

Vậy hãy đọc một chương trình đọc bảng với ba câu hỏi. Những hàng nào đã bị loại ra? Những dòng chữ nào đã thành lỗ hổng? Và tổng của các nhóm có bằng số hàng đã đi vào không?
