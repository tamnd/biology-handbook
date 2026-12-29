---
title: Lời giải
source: content/F6-programming-for-biologists/15-reading-r/solutions.md
source_hash: "9b9729ab"
translator: agent:f6-ch15
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-15-ready
1. 0, 1 và 2.
2. Không ai cân con chim ấy, nên khối lượng của nó là chưa biết chứ không phải bằng không. Một số không kéo trung bình xuống.
3. Độ dốc nói khối lượng tăng bao nhiêu khi chiều dài tăng một đơn vị. Đơn vị của nó là g cho 1 mm.
4. Bình phương của các khoảng cách theo chiều thẳng đứng từ các điểm đến đường thẳng.
:::

## Tự kiểm tra

::: answer chk:f6-15-heavier-bird
`[1] 3933.333`, rồi `[1] 3750`, rồi ba chênh lệch -183,3333, -133,3333 và 316,6667. Con chim thứ ba nặng nên kéo trung bình lên, vì thế hai con đầu giờ nằm dưới trung bình.
:::

::: answer chk:f6-15-no-filter
Adelie 152 và NA, Chinstrap 68 và `3733.`, Gentoo 124 và NA. Hai loài có mỗi loài một con chim không có khối lượng, và một lỗ hổng là đủ với `mean`. Chim quai mũ không có lỗ hổng nào.
:::

::: answer chk:f6-15-in-kg
Cả hai đều được chia cho 1 000: khoảng -5,78 và 0,0497. Độ dốc giờ tính bằng kg cho 1 mm. Đường thẳng vẫn là đường ấy.
:::

::: answer chk:f6-15-read-a-row
30 - 12 = 18 g cho 1 mm. Đường của Gentoo đi lên, chỉ kém dốc hơn đường của nhóm gốc.
:::

::: answer chk:f6-15-lines-only
Ba đường thẳng cùng các dải xám. Không ai còn thấy có bao nhiêu con chim, chúng nằm cách các đường bao xa, và một con chim quai mũ nặng 2 700 g đứng thấp hơn hẳn những con khác.
:::

::: answer chk:f6-15-which-is-wrong
Người bạn đã đặt hai biến ngược nhau: 0,0153 là độ dốc của `flipper ~ mass`, tính bằng mm cho 1 g. Hãy đọc dòng có `np.polyfit` trước tiên. Cánh chèo phải đứng đầu trong đó.
:::

## Nhớ lại

::: answer chk:f6-15-recall
1. Máy giữ 0,1 dưới dạng một số nhị phân ở gần 0,1 mà không bằng nó. Hãy hỏi xem chênh lệch có nhỏ hơn một giới hạn nhỏ hay không.
2. Hai *slice* dùng chung một dãy hộp, nên thay đổi hiện ra ở cả hai.
3. Một trường hợp bạn đã tính bằng tay, hoặc một giá trị do một phương pháp khác cho.
4. Mỗi hàng là một quan sát, mỗi cột là một biến, và mỗi ô giữ một giá trị.
5. Khoảng cách từ vạch đầu tiên đến giá trị, chia cho khoảng cách giữa vạch đầu và vạch cuối.
6. Trong nhiều khoảng được làm theo cách này, khoảng 95 trên 100 chứa giá trị thật.
7. Năm nào người ta ăn nhiều kem thì có nhiều ngày nóng, và ngày nóng thì người ta đi bơi. Cái nóng là biến ẩn.
:::

## Bài tập

::: answer exr:f6-15-read-aloud
1. `lengths` nhận ba giá trị 41, 38 và 52. 2. Giá trị thứ hai trong số đó, 38. 3. Lấy `raw`, rồi giữ các hàng Gentoo, rồi cho xem năm hàng đầu. 4. Khớp một đường thẳng trong đó cánh được mô hình hoá theo tuổi, với bảng `sparrows`.
:::

::: solution exr:f6-15-read-aloud
Các chữ "nhận", "rồi" và "được mô hình hoá theo" thay cho `<-`, `|>` và `~`. Hai dấu bằng ở dòng 3 đặt một câu hỏi, như trong Go. Ở dòng 4, các tên `wing` và `age` phải là cột của `sparrows`.
:::

::: answer exr:f6-15-places
1. 9. 2. 72 144 216 288. 3. 7,5. 4. `numeric(0)`. Trong Go, `days[3]` là 12, và `days[0]` là 3.
:::

::: solution exr:f6-15-places
Vị trí 3 đếm từ 1 là giá trị thứ ba, 9. Phép nhân tác động lên từng vị trí: 3 × 24 = 72 và cứ thế, số ngày đổi ra số giờ. Tổng là 30, và 30 / 4 = 7,5. Trong R không có vị trí 0. Dòng 1 và dòng 4 khác với Go, vì Go đếm từ 0.
:::

::: answer exr:f6-15-sentence-to-formula
1. `eggs ~ mother_mass`. 2. `height ~ light + water`. 3. `heart_rate ~ temperature * kind`.
:::

::: solution exr:f6-15-sentence-to-formula
Thứ được mô hình hoá đứng bên trái. "Và" là dấu cộng. "Với một độ dốc cho mỗi loại" là dấu sao. `height ~ light * water` chỉ là một đáp án hợp lí cho câu 2 nếu bạn muốn nói rằng ánh sáng giúp nhiều hơn khi có nhiều nước hơn.
:::

::: answer exr:f6-15-ten-millimetres
Khoảng 3 660 g và 5 151 g. Với chim non là -812 g, điều không thể có.
:::

::: solution exr:f6-15-ten-millimetres
49,69 × 190 = 9441,1, và 9441,1 - 5780,83 = 3660,3 g. 49,69 × 220 = 10931,8, và kết quả là 5151,0 g. 49,69 × 100 = 4969, và kết quả là -811,8 g. Bảng chứa những con trưởng thành có cánh chèo từ 172 đến 231 mm. Một con chim non nằm xa ngoài khoảng ấy, và cơ thể nó cũng thuộc một kiểu khác.
:::

::: answer exr:f6-15-strangers-pipe
2. Dòng cuối chỉ giữ hai cột. Hãy viết `select(Species, Sex, kg)`. 3. Nhờ dòng `arrange(desc(kg))`.
:::

::: solution exr:f6-15-strangers-pipe
Lấy bảng. Rồi giữ những con chim của đảo Dream có giới tính đã biết, và làm một cột `kg` từ khối lượng tính bằng g. Rồi xếp các hàng thành cụm theo loài và giới tính, và biến mỗi cụm thành một hàng với trung bình của nó. Rồi xếp các hàng từ lớn nhất, và giữ hai cột. `desc` là viết tắt của "descending", giảm dần. Hai trung bình của con đực, 4,05 và 3,94 kg, thuộc về Adélie và quai mũ, và chỉ sau khi đổi dòng ấy bạn mới nói được như vậy.
:::

::: answer exr:f6-15-species-first
3 700,7 g, 3 733,1 g và 5 076,1 g, các trung bình trong bảng ở @sec:a-data-frame-and-a-pipe.
:::

::: solution exr:f6-15-species-first
Khi bên phải không có chiều dài nào, tung độ gốc là trung bình của nhóm gốc, Adélie. Hai số kia là chênh lệch: 3700,7 + 32,4 = 3733,1 và 3700,7 + 1375,4 = 5076,1. Trung bình thứ ba đúng ra là 5 076,0 g, chữ số cuối lệch đi do làm tròn. Khi bỏ tung độ gốc thì không còn nhóm gốc, và mỗi hàng chứa chính trung bình:

```text file=examples/F6/c15species/session.txt region=no-start
$ Rscript nostart.R
   speciesAdelie speciesChinstrap    speciesGentoo
          3700.7           3733.1           5076.0
```
:::

::: answer exr:f6-15-soil-in-the-trays
1. Kết quả thứ hai và thứ năm. 2. Nó dùng đi dùng lại hai giá trị: 10, 20, 10, 20, 10, 20. 3. `soil <- c(10, 10, 10, 20, 20, 20)`.
:::

::: solution exr:f6-15-soil-in-the-trays
Cây 2 đứng trong khay 1, nên nó cao 38 - 10 = 28 mm chứ không phải 18. Cây 5 đứng trong khay 2, nên nó cao 60 - 20 = 40 mm chứ không phải 50. Các cây khác đúng nhờ may mắn. R lặp lại một vectơ ngắn cho đến khi nó dài bằng vectơ kia [@rintro2026]. Với một số duy nhất, chẳng hạn một trung bình, đó là điều bạn muốn. Ở đây sáu chia hết cho hai, nên R không thấy gì lạ.
:::

::: answer exr:f6-15-the-square
1. Hai và ba. 2. Nó giữ cho phép tính bên trong không bị đọc như một công thức. 3. 32,0 cm².
:::

::: solution exr:f6-15-the-square
Trong một công thức, `^` không có nghĩa là luỹ thừa, nên `width + width^2` thành `width`, và bình phương mất đi mà không có thông báo nào. Lần khớp thứ hai cho 0,2 - 0,1386 × 4 + 2,0214 × 16 = 0,2 - 0,554 + 32,343 = 31,99 cm². Giá trị đo được là 31,8 cm². Số hệ số là phép thử tốt nhất: một hệ số mà bạn xin đã không có mặt.
:::

::: answer exr:f6-15-orange-trees
1. Đường của thân cây tăng 0,107 mm mỗi ngày, khoảng 39 mm mỗi năm. 2. Năm cây. Khoảng ấy sẽ quá hẹp. 3. `circumference ~ age * Tree`, với mười hệ số.
:::

::: solution exr:f6-15-orange-trees
0,107 × 365 = 39,1 mm. Mỗi cây được đo bảy lần, và 5 × 7 = 35. Bảy lần nhìn một cái cây không phải là bảy cái cây: một cây to thì lần nào cũng to. `lm` đếm 35 nhân chứng riêng rẽ và quá tin vào mình. Với dấu sao, mỗi cây trong năm cây có một tung độ gốc và một độ dốc, nên có mười hệ số.
:::

::: answer exr:f6-15-where-is-the-colour
1. Ba. 2. Một. 3. Ba. 4. Không có đường nào.
:::

::: solution exr:f6-15-where-is-the-colour
Lớp đường làm một đường cho mỗi nhóm mà nó thấy. Ở 1, nó lấy các nhóm từ dòng đầu, ở 3 từ `aes` của chính nó. Ở 2, chỉ các điểm biết về loài. Ở 4 không có lớp đường, và hình cho thấy các điểm trong ba màu.
:::

::: answer exr:f6-15-from-go-to-r
```r file=examples/F6/c15sex/sexes.R.txt region=species-sex
raw |>
  filter(!is.na(`Body Mass (g)`), !is.na(Sex)) |>
  mutate(species = sub(" .*", "", Species)) |>
  group_by(species, Sex) |>
  summarise(birds = n(), mass = mean(`Body Mass (g)`),
            .groups = "drop")
```
:::

::: solution exr:f6-15-from-go-to-r
`group_by` với hai cái tên làm một cụm cho mỗi cặp, như văn bản ghép đã làm trong *map*. Kết quả có sáu hàng, với 73, 73, 34, 34, 58 và 61 con chim, tất cả là 333.
:::

::: answer exr:f6-15-judge-the-claim
Câu ấy khẳng định nhiều hơn điều dữ liệu cho thấy, vì khoảng tin cậy chứa số 0.
:::

::: solution exr:f6-15-judge-the-claim
Chênh lệch có thể là 17 g cho 1 mm về phía này hoặc 14 về phía kia. Tốt hơn: "68 con chim quai mũ và 151 con Adélie của chúng tôi không cho thấy hai độ dốc có khác nhau hay không. Chênh lệch là 1,7 g cho 1 mm, với khoảng tin cậy 95 phần trăm từ -13,7 đến 17,2." Cũng đừng viết rằng hai độ dốc bằng nhau.
:::

::: answer exr:f6-15-two-ways-to-lose
A và B cùng cho 4 201,8 g. C cho 4 177,4 g.
:::

::: solution exr:f6-15-two-ways-to-lose
A và B đều lấy trung bình của 342 con chim. C chia cùng tổng ấy cho 344: 4201,8 × 342 / 344 = 4177,4 g. Hai số không giả làm mất 24 g. A và B khác nhau ở những gì theo sau: sau A, hai con chim vắng mặt trong mọi bước về sau, còn sau B chúng vẫn ở trong bảng.
:::

::: answer exr:f6-15-weighted-slope
3. 49,69 g cho 1 mm, với trọng số khoảng 22 và 78 phần trăm.
:::

::: hint exr:f6-15-weighted-slope
Hãy viết $x - \bar x = (x - \bar x_s) + (\bar x_s - \bar x)$, trong đó $\bar x_s$ là trung bình của loài. Khi bạn bình phương rồi cộng qua các con chim của một loài, tích chéo có thừa số $\sum (x - \bar x_s)$. Tổng này lớn bằng bao nhiêu? Ở bước cuối, 14 953 × 40,705 + 52 473 × 52,245 là khoảng 3 350 100, và hai trọng số cộng lại là 67 426.
:::

::: answer exr:f6-15-a-paper-of-your-own
Của riêng bạn. Nó nên có một câu cho công thức, nhóm gốc, ý nghĩa của một hàng, và hai số đếm hàng.
:::

::: hint exr:f6-15-a-paper-of-your-own
Nhiều tạp chí yêu cầu một mục về dữ liệu và mã ở gần cuối bài báo. Hãy tìm ở đó địa chỉ của một kho lưu trữ. Trong tập lệnh, tìm `~` trước, rồi đến `filter`, `subset`, `na.omit` và `na.rm`. Nếu một cái tên trong công thức không nói gì với bạn, hãy xem README của dữ liệu.
:::
