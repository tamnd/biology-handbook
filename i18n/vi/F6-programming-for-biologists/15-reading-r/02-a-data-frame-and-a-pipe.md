---
title: Khung dữ liệu và đường ống
source: content/F6-programming-for-biologists/15-reading-r/02-a-data-frame-and-a-pipe.md
source_hash: "50a41621"
translator: agent:f6-ch15
reviewed_by: ""
---

Ở tổ số 2 của nghiên cứu, một con trưởng thành đã được đo còn bạn đời của nó thì chưa. Bạn đã gặp đôi chim ấy ở Chương 7, Tệp và bảng. Ở đó cần hai tệp Go để đọc bảng và để một con chim như thế ra ngoài kèm một ghi chú. Một tập lệnh R đọc và loại ra chỉ trong vài dòng, và việc của bạn là tìm xem ở đâu.

## Một bảng có tên

Bảng trở thành một [[data-frame|khung dữ liệu]]: một bộ các cột dài bằng nhau, cột nào cũng có tên, và mỗi cột là một vectơ thuộc loại bạn đã gặp ở @sec:a-language-made-for-tables. Đây là phần đầu của một tập lệnh, `birds.R`, theo lối viết mà bạn sẽ thấy cạnh nhiều bài báo:

```r file=examples/F6/c15birds/birds.R.txt region=clean
library(readr)
library(dplyr, warn.conflicts = FALSE)

raw <- read_csv("penguins-raw.csv", show_col_types = FALSE)

birds <- raw |>
  rename(flipper = `Flipper Length (mm)`,
         mass = `Body Mass (g)`) |>
  mutate(species = sub(" .*", "", Species)) |>
  select(species, flipper, mass) |>
  filter(!is.na(flipper), !is.na(mass))

head(birds, 3)
```

```text file=examples/F6/c15birds/session.txt region=clean
$ Rscript birds.R
# A tibble: 3 × 3
  species flipper  mass
  <chr>     <dbl> <dbl>
1 Adelie      181  3750
2 Adelie      186  3800
3 Adelie      195  3250
```

Hai dòng đầu đi lấy công cụ. Nhiều hàm có sẵn trong R. Những hàm khác nằm trong các *gói* mà mọi người chia sẻ, và `library(readr)` làm cho các hàm của gói `readr` sẵn sàng để dùng. Cụm `warn.conflicts = FALSE` giữ cho một ghi chú không bị in ra.

Quên dòng có `library`, và lời gọi đầu tiên đến gói sẽ hỏng:

```text file=examples/F6/c15library/session.txt region=forgot
$ Rscript forgot.R
Error in read_csv("penguins-raw.csv", show_col_types = FALSE) :
  could not find function "read_csv"
Execution halted
```

Thông báo nói rằng không tìm thấy hàm nào có tên này. Cái tên thì đúng, chỉ có ngăn kéo chứa nó là còn đóng.

## Đọc đường ống là "rồi"

Dấu `|>` là một đường ống. Nó lấy thứ đứng bên trái và đưa cho hàm bên phải, làm giá trị đầu tiên trong ngoặc. Vậy `birds |> head(3)` là một cách viết khác của `head(birds, 3)` [@rpipe2026]. Cái được là cho mắt: các bước đứng đúng theo thứ tự chúng xảy ra. Hãy đọc `<-` là "nhận" và `|>` là "rồi".

| Dòng | Bằng lời | Số hàng | Số cột |
| --- | --- | --- | --- |
| `raw` | lấy bảng như lúc đọc vào | 344 | 17 |
| `rename(...)` | rồi đặt tên ngắn cho hai cột | 344 | 17 |
| `mutate(...)` | rồi làm một cột mới, `species` | 344 | 18 |
| `select(...)` | rồi giữ ba cột | 344 | 3 |
| `filter(...)` | rồi giữ những hàng có đủ hai số | 342 | 3 |

Ba dấu trong đoạn mã này cần một lời giải thích. Hai dấu huyền quanh `` `Flipper Length (mm)` `` giữ liền một cái tên có khoảng trắng bên trong. Lời gọi `sub` cắt bỏ khoảng trắng đầu tiên của tên cùng mọi thứ phía sau, nên `Adelie Penguin (Pygoscelis adeliae)` thành `Adelie`. Và `!` lật ngược một câu hỏi, như trong Go: `is.na(mass)` hỏi ô ấy có phải là lỗ hổng không, còn `!is.na(mass)` hỏi điều ngược lại.

Vậy dòng có `filter` là nơi hai con chim rời khỏi nghiên cứu. Nó không in ra gì. Khi đọc một tập lệnh, hãy tìm `filter`, `na.rm`, `na.omit` và `drop_na` trước. Mỗi thứ đều bỏ đi một cái gì đó, và không thứ nào nói là bao nhiêu.

Kết quả bắt đầu bằng phần đầu của riêng nó. `# A tibble: 3 × 3` nói rằng có ba hàng và ba cột; *tibble* là loại khung dữ liệu mà các gói này tạo ra. Dưới mỗi tên là loại giá trị của cột: `<chr>` cho văn bản, `<dbl>` cho số có phần thập phân, và về sau là `<int>` cho số nguyên.

## Chia nhóm mà không cần map

Trong Go, bạn giữ một tổng và một số đếm cho mỗi loài trong một *map*. Ở đây, chính việc ấy có hai cái tên:

```r file=examples/F6/c15birds/groups.R.txt region=groups
source("birds.R")

birds |>
  group_by(species) |>
  summarise(birds = n(), mass = mean(mass))
```

```text file=examples/F6/c15birds/session.txt region=groups
$ Rscript groups.R
# A tibble: 3 × 3
  species   birds  mass
  <chr>     <int> <dbl>
1 Adelie      151 3701.
2 Chinstrap    68 3733.
3 Gentoo      123 5076.
```

Dòng đầu, `source("birds.R")`, chạy tập lệnh kia, và sau đó các chiếc hộp của nó đã có ở đây. Tiếp theo, `group_by` xếp các hàng thành cụm, mỗi loài một cụm, và `summarise` biến mỗi cụm thành một hàng. Hàm `n()` đếm số hàng của một cụm. @fig:f6-15-pipe đi theo bảy hàng trên con đường ấy. Hãy tính ba số trung bình của nó bằng tay.

::: figure fig:f6-15-pipe {fig=f6-15-pipe width=1 alt="Bốn chặng có mũi tên ở giữa. Một bảng có bảy hàng, mỗi hàng có một loài và một khối lượng: 3750, 3250 và NA cho hình tròn, 3500 và 3900 cho hình vuông, 4500 và 5700 cho hình tam giác. Sau filter còn sáu hàng. Sau group_by chúng đứng thành ba cụm hai hàng. Sau summarise còn ba hàng với các trung bình 3500, 3700 và 5100."}
Bảy hàng của bảng chim cánh cụt đi qua một đường ống. Bảng ngắn đi hai lần: một lần vì một lỗ hổng bị bỏ ra, và một lần vì hai hàng thành một số trung bình.
:::

Các trung bình là 3 701 g, 3 733 g và 5 076 g, đúng những con số của chương trình Go của bạn. Dấu chấm ở cuối `3701.` nói rằng còn những chữ số nữa mà không được in ra.

Có một thói quen tiết kiệm nhiều thời gian khi gặp một đường ống dài. Hãy che mọi dòng trừ dòng đầu, chạy tập lệnh đến đó, và nhìn vào bảng. Rồi thêm một dòng và nhìn lại.

::: check chk:f6-15-no-filter
Có người xoá dòng `filter` trong `birds.R` rồi chạy lại `groups.R`. Ba hàng sẽ cho thấy gì? Hãy dùng quy tắc về NA ở @sec:a-language-made-for-tables.
:::

Trong những tập lệnh cũ hơn, bạn sẽ gặp `%>%` ở chỗ cuốn sách này viết `|>`. Nó đến từ một gói và làm cùng một việc trong mọi tập lệnh của chương này.
