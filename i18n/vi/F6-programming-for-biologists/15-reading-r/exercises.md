---
title: Bài tập
source: content/F6-programming-for-biologists/15-reading-r/exercises.md
source_hash: "8597ad79"
translator: agent:f6-ch15
reviewed_by: ""
---

Một sao là bài ngắn, ba sao là một dự án nhỏ. Phần lớn các bài cần giấy và không cần máy tính. Hãy viết câu trả lời của bạn ra trước khi chạy bất cứ thứ gì.

::: exercise exr:f6-15-read-aloud {level=1 kind=context}
Hãy viết mỗi dòng thành một câu bằng lời thường.

1. `lengths <- c(41, 38, 52)`
2. `lengths[2]`
3. `raw |> filter(species == "Gentoo") |> head(5)`
4. `lm(wing ~ age, data = sparrows)`
:::

::: exercise exr:f6-15-places {level=1 kind=computation}
Trong R, `days <- c(3, 6, 9, 12)`. Hãy dự đoán mỗi dòng in ra gì.

1. `days[3]`
2. `days * 24`
3. `mean(days)`
4. `days[0]`

Trong bốn dòng, dòng nào có đáp án khác trong Go với cùng con số trong ngoặc, và đáp án đó là gì?
:::

::: exercise exr:f6-15-sentence-to-formula {level=1 kind=context}
Hãy đổi mỗi câu thành một công thức mô hình. Chọn những cái tên rõ ràng cho các cột.

1. Số trứng trong một tổ được mô hình hoá theo khối lượng của con mẹ.
2. Chiều cao của một cây con được mô hình hoá theo ánh sáng và nước của nó.
3. Nhịp tim của một con vật được mô hình hoá theo nhiệt độ, với một độ dốc cho mỗi loại con vật.
:::

::: exercise exr:f6-15-ten-millimetres {level=1 kind=estimation}
Hãy dùng đường thẳng -5780,83 + 49,69 × cánh chèo. Nó cho khối lượng nào với cánh chèo dài 190 mm, và nào với 220 mm? Nó cho khoảng bao nhiêu với một con chim non có cánh chèo dài 100 mm? Bạn có tin con số thứ ba không?
:::

::: exercise exr:f6-15-strangers-pipe {level=2 kind=data}
Đoạn này nằm trong tập lệnh của một người khác. `raw` là bảng chim cánh cụt.

```r file=examples/F6/c15sex/stranger.R.txt region=stranger
raw |>
  filter(Island == "Dream", !is.na(Sex)) |>
  mutate(kg = `Body Mass (g)` / 1000) |>
  group_by(Species, Sex) |>
  summarise(kg = mean(kg), .groups = "drop") |>
  arrange(desc(kg)) |>
  select(Sex, kg)
```

```text file=examples/F6/c15sex/session.txt region=stranger
$ Rscript stranger.R
# A tibble: 4 × 2
  Sex       kg
  <chr>  <dbl>
1 MALE    4.05
2 MALE    3.94
3 FEMALE  3.53
4 FEMALE  3.34
```

1. Hãy viết mỗi dòng của đường ống thành một câu.
2. Trong bảng này, đảo Dream có chim Adélie và chim quai mũ. Vì sao nhìn kết quả thì không ai nói được hàng nào là loài nào? Hãy đổi một dòng.
3. Không đọc các con số, làm sao bạn biết các hàng được xếp giảm dần?
:::

::: exercise exr:f6-15-species-first {level=2 kind=computation}
Bên phải của một công thức có thể là một loài và không có gì khác:

```r file=examples/F6/c15species/species.R.txt region=species
round(coef(lm(mass ~ species, data = birds)), 1)
```

```text file=examples/F6/c15species/session.txt region=run
$ Rscript species.R
     (Intercept) speciesChinstrap    speciesGentoo
          3700.7             32.4           1375.4
```

Hãy tính khối lượng trung bình của mỗi loài từ ba con số. Bảng nào của chương này xác nhận chúng? Kết quả sẽ thế nào với `mass ~ species - 1`?
:::

::: exercise exr:f6-15-soil-in-the-trays {level=2 kind=data}
Sáu cây con được đo từ đáy khay của chúng. Ba cây đầu đứng trong khay 1 có 10 mm đất, ba cây cuối trong khay 2 có 20 mm. Một sinh viên trừ phần đất đi (các con số bịa ra, tính bằng mm):

```r file=examples/F6/c15recycle/pots.R.txt region=pots
# Heights in mm of six seedlings, and the soil in their trays.
heights <- c(41, 38, 52, 47, 60, 55)
soil <- c(10, 20)
heights - soil
```

```text file=examples/F6/c15recycle/session.txt region=run
$ Rscript pots.R
[1] 31 18 42 27 50 35
```

1. Hai kết quả nào trong sáu kết quả là sai?
2. R đã làm gì với vectơ ngắn? Vì sao không có thông báo nào?
3. Hãy viết vectơ `soil` cho đáp án đúng.
:::

::: exercise exr:f6-15-the-square {level=2 kind=computation}
Diện tích của một chiếc lá tăng theo bình phương bề rộng của nó. Một sinh viên khớp điều này hai lần (các con số bịa ra):

```r file=examples/F6/c15square/square.R.txt region=square
width <- c(1, 2, 3, 4, 5)       # leaf width in cm
area <- c(2.1, 7.9, 18.2, 31.8, 50.1)  # leaf area in cm^2
coef(lm(area ~ width + width^2))
coef(lm(area ~ width + I(width^2)))
```

```text file=examples/F6/c15square/session.txt region=run
$ Rscript square.R
(Intercept)       width
     -13.95       11.99
(Intercept)       width  I(width^2)
  0.2000000  -0.1385714   2.0214286
```

1. Cả hai công thức đều xin một bình phương. Mỗi lần khớp có mấy hệ số?
2. `I(...)` làm gì?
3. Dùng lần khớp thứ hai để tính diện tích của một chiếc lá rộng 4 cm. Bảng ghi 31,8 cm².
:::

::: exercise exr:f6-15-orange-trees {level=2 kind=data}
R mang theo một bảng về năm cây cam. Tuổi tính bằng ngày, và chu vi thân cây tính bằng mm [@rorange2026].

```r file=examples/F6/c15orange/orange.R.txt region=orange
head(Orange, 3)
line <- lm(circumference ~ age, data = Orange)
round(coef(line), 3)
```

```text file=examples/F6/c15orange/session.txt region=run
$ Rscript orange.R
  Tree age circumference
1    1 118            30
2    1 484            58
3    1 664            87
(Intercept)         age
     17.400       0.107
```

1. Hãy nói bằng lời 0,107 nghĩa là gì. Theo đường thẳng này, một thân cây to thêm bao nhiêu trong một năm 365 ngày?
2. Bảng có 35 hàng. Có bao nhiêu cái cây, và điều đó nói gì về khoảng tin cậy mà `lm` sẽ cho?
3. Hãy viết một công thức cho mỗi cây một độ dốc riêng. Nó sẽ có bao nhiêu hệ số?
:::

::: exercise exr:f6-15-where-is-the-colour {level=2 kind=context}
Với mỗi đoạn mã, hãy nói hình có mấy đường. `birds` chứa ba loài.

1. `ggplot(birds, aes(flipper, mass, colour = species)) + geom_smooth(method = "lm")`
2. `ggplot(birds, aes(flipper, mass)) + geom_smooth(method = "lm") + geom_point(aes(colour = species))`
3. `ggplot(birds, aes(flipper, mass)) + geom_smooth(aes(colour = species), method = "lm")`
4. `ggplot(birds, aes(flipper, mass, colour = species)) + geom_point()`
:::

::: exercise exr:f6-15-from-go-to-r {level=2 kind=computation}
Đoạn Go này dùng những con chim cánh cụt của Chương 7. Những con không rõ giới tính đã bị bỏ ra từ trước.

`for _, bird := range birds { name := bird.species + " " + bird.sex; sum[name] += bird.mass; n[name]++ }`

Hãy viết một đường ống trong R bắt đầu từ `raw` và cho số con chim cùng khối lượng trung bình của mỗi loài và mỗi giới tính.
:::

::: exercise exr:f6-15-judge-the-claim {level=2 kind=context}
Một bản tóm tắt viết rằng ở chim quai mũ, khối lượng tăng theo cánh chèo nhanh hơn ở chim Adélie, hơn 1,7 g cho 1 mm. Khoảng tin cậy 95 phần trăm của chênh lệch này là từ -13,7 đến 17,2. Hãy đánh giá câu ấy, và viết một câu tốt hơn.
:::

::: exercise exr:f6-15-two-ways-to-lose {level=2 kind=data}
Ba tập lệnh bắt đầu từ bảng thô có 344 hàng. Tập lệnh A gọi `filter(!is.na(mass))` rồi lấy `mean(mass)`. Tập lệnh B lấy `mean(mass, na.rm = TRUE)` mà không lọc. Tập lệnh C biến mỗi NA thành 0 trước. Những tập lệnh nào cho cùng kết quả? Hai trong 344 khối lượng bị khuyết, và trung bình của các số còn lại là 4 201,8 g. Hãy tính kết quả của tập lệnh C.
:::

::: exercise exr:f6-15-weighted-slope {level=3 kind=derivation}
Độ dốc của một đường bình phương tối thiểu là $S_{xy} / S_{xx}$. Ở đây $S_{xx}$ là tổng của các bình phương $(x - \bar x)^2$, và $S_{xy}$ là tổng của các tích $(x - \bar x)(y - \bar y)$. Hãy tách mỗi khoảng cách đến trung bình chung thành hai bước: từ con chim đến trung bình của loài nó, và từ đó đến trung bình chung.

1. Hãy chứng tỏ rằng $S_{xx}$ là tổng của một phần bên trong các loài và một phần giữa các loài, và điều đó cũng đúng cho $S_{xy}$.
2. Hãy chứng tỏ rằng độ dốc qua mọi con chim là một trung bình có trọng số của độ dốc bên trong và độ dốc ở giữa, với hai phần của $S_{xx}$ làm trọng số.
3. Với chim cánh cụt, các phần của $S_{xx}$ là 14 953 bên trong và 52 473 ở giữa, tính bằng mm². Hai độ dốc là 40,705 và 52,245 g cho 1 mm. Hãy kiểm tra rằng bạn được 49,69.
:::

::: exercise exr:f6-15-a-paper-of-your-own {level=3 kind=context}
Hãy tìm một bài báo mở về sinh thái hoặc tập tính động vật có kèm tập lệnh R và dữ liệu. Chép ra một công thức mô hình. Viết câu của nó, nêu tên nhóm gốc nếu có, và nói một hàng của bảng là gì. Rồi tìm chỗ mà các hàng bị bỏ ra. Nếu tập lệnh nói là bao nhiêu, hãy so với bài báo. Đừng gửi gì cho ai cả.
:::
