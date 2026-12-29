---
title: Một phép phân tích, ba ngôn ngữ
source: content/F6-programming-for-biologists/15-reading-r/06-one-analysis-three-languages.md
source_hash: "e94f9a5f"
translator: agent:f6-ch15
reviewed_by: ""
---

Hai người ngồi cùng một bàn với dữ liệu chim cánh cụt. Một người làm bằng Go, người kia bằng Python, và bài báo trước mặt họ được làm bằng R. Mỗi bên có một độ dốc của khối lượng theo cánh chèo. Nếu ba con số khớp nhau, họ biết được gì? Còn nếu không, ai sai?

Đây là phép phân tích bằng R, viết theo cách khác với lần trước, dùng `lm` và R trơn thay cho `dplyr`:

```r file=examples/F6/c15three/slope.R.txt region=whole
library(readr)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)
names(raw)[names(raw) == "Flipper Length (mm)"] <- "flipper"
names(raw)[names(raw) == "Body Mass (g)"] <- "mass"
birds <- subset(raw, !is.na(flipper) & !is.na(mass))
line <- lm(mass ~ flipper, data = birds)
slope <- coef(line)[2]
cat(sprintf("%d birds, %.2f g for 1 mm\n", nrow(birds), slope))
```

`names(raw)` là vectơ chứa tên các cột. Dòng ấy lấy vị trí có tên là `Flipper Length (mm)` và đặt vào đó một tên ngắn. `subset` làm việc của `filter`, và `&` nghĩa là "và". Ở dòng cuối, `sprintf` điền các con số vào một văn bản, như `fmt.Printf` trong Go.

Cũng việc ấy trong Python:

```python file=examples/F6/c15three/slope.py.txt region=whole
import numpy as np
import pandas as pd

raw = pd.read_csv("penguins-raw.csv")
birds = raw.rename(columns={"Flipper Length (mm)": "flipper",
                            "Body Mass (g)": "mass"})
birds = birds.dropna(subset=["flipper", "mass"])
slope, start = np.polyfit(birds.flipper, birds.mass, 1)
print(f"{len(birds)} birds, {slope:.2f} g for 1 mm")
```

Chương trình Go dài gấp khoảng tám lần. Nó đọc bảng bằng `encoding/csv`, bỏ các hàng có NA, và dùng hàm `fitLine` mà bạn đã biết. Cả ba chạy trên cùng một tệp:

```text file=examples/F6/c15three/session.txt region=three
$ go run . penguins-raw.csv
342 birds, 49.69 g for 1 mm
$ python3 slope.py
342 birds, 49.69 g for 1 mm
$ Rscript slope.R
342 birds, 49.69 g for 1 mm
```

@fig:f6-15-three-languages đặt những bước như nhau lên cùng một dòng. Hãy đọc theo chiều ngang trước, rồi từ trên xuống.

::: figure fig:f6-15-three-languages {fig=f6-15-three-languages width=1 alt="Một bảng có bốn hàng và ba cột mang tên Go, Python và R. Hàng một, một tờ giấy có các dòng: bảng được đọc vào, bằng csv.NewReader, pd.read_csv hoặc read_csv. Hàng hai, một bảng có một hàng bị gạch: các lỗ hổng bị bỏ ra. Hàng ba, một đường qua các điểm: đường thẳng được khớp, bằng fitLine, np.polyfit hoặc lm. Hàng bốn: đáp án là 49.69 ở cả ba cột."}
Một phép phân tích trong ba ngôn ngữ. Từ ngữ thay đổi còn các bước thì không. Ba dấu chấm thay cho những chữ được lược ở đây và có in trong các đoạn mã.
:::

## Cái gì giống nhau, cái gì không

Bốn bước giống nhau: đọc, bỏ ra, khớp, in. Chỗ khác nhau nằm ở việc mỗi ngôn ngữ làm gì khi bạn không nói gì:

| Câu hỏi | Go | Python với pandas | R |
| --- | --- | --- | --- |
| Số của vị trí đầu tiên | 0 | 0 | 1 |
| Trung bình của một cột có lỗ hổng | quy tắc của bạn | bỏ qua lỗ hổng | NA |
| Thứ tự của x và y khi khớp | `fitLine(x, y)` | `np.polyfit(x, y, 1)` | `y ~ x` |
| Thứ tự của hai kết quả | độ dốc, tung độ gốc | độ dốc, tung độ gốc | tung độ gốc, độ dốc |

Hai hàng cuối gây ra những lỗi lặng lẽ. Trong R, khối lượng đứng trước, còn ở hai ngôn ngữ kia thì cánh chèo đứng trước. Và `coef(line)[2]` là độ dốc trong R, vì tung độ gốc đến trước và vì R đếm từ 1.

## Sự trùng khớp cho thấy điều gì

Hai người ấy có 49,69 ba lần. Ba chương trình không chung dòng nào đi đến cùng một con số. Vậy một sơ suất ở một trong ba, như lấy nhầm cột hay đảo nhầm cặp, giờ khó xảy ra. Với công việc của chính bạn, đây là một phép thử chặt: viết lại bước ấy trong một ngôn ngữ khác, rồi so sánh.

Sự trùng khớp không cho thấy nhiều hơn thế. Cả ba đọc cùng một tệp, bỏ ra cùng hai con chim, và hỏi cùng một câu hỏi. Nếu một độ dốc chung là câu hỏi sai cho ba loài, thì nó sai trong cả ba ngôn ngữ.

::: check chk:f6-15-which-is-wrong
Một người bạn làm lại phép phân tích bằng Python và được độ dốc 0,0153. Chương trình Go của bạn cho 49,69. Khả năng lớn nhất là chuyện gì đã xảy ra? Bạn đọc dòng nào trong chương trình của người bạn trước tiên?
:::

## Đi theo một độ dốc quay ngược

::: lab lab:f6-15-beaks (Độ dốc quay ngược) {kind=data data=penguins hazard=0 minutes=60 people=none}
*Câu hỏi.* Chim cánh cụt có mỏ dài hơn thì mỏ dày hơn hay dẹt hơn? Độ dày là chiều cao của mỏ, từ mép trên xuống mép dưới.

*Dự đoán của bạn.* Hãy viết ra dấu của độ dốc của `depth ~ length` cho mọi con chim gộp lại. Rồi viết ra dấu mà bạn chờ đợi bên trong một loài.

::: safety
Hoạt động này không có mối nguy nào ngoài màn hình và bàn phím. Hãy làm trong một thư mục mới với một bản sao của bảng, để tệp thô giữ nguyên như cũ.
:::

*Bạn cần.* Một máy tính có R và tệp `penguins-raw.csv` trong thư mục `data/F6/penguins/extract` của bộ sách này. R miễn phí. Hãy lấy nó từ `r-project.org`. Rồi mở R và gõ `install.packages(c("readr", "dplyr", "ggplot2"))` một lần. Lệnh này tải các gói về, và có thể mất vài phút. Chương này được làm với R 4.6.2, dplyr 1.2.1, readr 2.2.0 và ggplot2 4.0.5.

*Các bước.*

1. Gõ tập lệnh dưới đây vào tệp `beak.R` đặt cạnh bảng. Trong tệp thô, các cột này mang tên *culmen*, tức là sống mỏ, gờ chạy dọc phía trên của mỏ.
2. Trước khi chạy, hãy đọc to nó lên. Nói "nhận", "rồi" và "được mô hình hoá theo" ở đúng chỗ.
3. Chạy `Rscript beak.R`. So hai độ dốc với dự đoán của bạn.
4. Đổi dấu cộng của công thức cuối thành dấu sao. Tính độ dốc của từng loài.
5. Vẽ nó ra: lấy tập lệnh ở @sec:a-plot-built-in-layers, buộc `length` vào x và `depth` vào y. Làm một hình có một đường và một hình có ba đường.

```r file=examples/F6/c15beak/beak.R.txt region=beak
library(readr)
library(dplyr, warn.conflicts = FALSE)

beaks <- read_csv("penguins-raw.csv", show_col_types = FALSE) |>
  rename(length = `Culmen Length (mm)`,
         depth = `Culmen Depth (mm)`) |>
  mutate(species = sub(" .*", "", Species)) |>
  filter(!is.na(length), !is.na(depth))

round(coef(lm(depth ~ length, data = beaks)), 3)
round(coef(lm(depth ~ length + species, data = beaks)), 3)
```

```text file=examples/F6/c15beak/session.txt region=run
$ Rscript beak.R
(Intercept)      length
     20.885      -0.085
     (Intercept)           length speciesChinstrap    speciesGentoo
          10.592            0.200           -1.933           -5.106
```

*Phân tích.* Độ dốc thứ nhất âm và độ dốc thứ hai dương. Hãy nhìn hai hình của bạn và giải thích vì sao cả hai cùng đúng được. Loài nào kéo đầu bên phải của đường duy nhất xuống?

*Điều có thể sai.* Với dấu sao, hai trong sáu hàng là độ dốc phải được cộng vào nhóm gốc. Nếu đọc chúng như chính độ dốc, bạn được 0,043 cho loài quai mũ thay vì 0,222.

*Bước tiếp theo.* Một tờ báo in hình thứ nhất dưới đầu đề "Mỏ dài là mỏ dẹt". Hãy viết hai câu gửi toà soạn.
:::
