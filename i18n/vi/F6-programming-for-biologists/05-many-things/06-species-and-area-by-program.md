---
title: Loài và diện tích, bằng chương trình
source: content/F6-programming-for-biologists/05-many-things/06-species-and-area-by-program.md
source_hash: "e4fd8554"
translator: agent:f6-ch05
reviewed_by: ""
---

Ta trở lại khoảng đất trống giữa các cây dương rung. Hai ô vuông nằm cạnh nhau có nhiều loại cây hơn một ô, nhưng không nhiều gấp đôi, vì phần lớn tên của ô thứ hai đã có trong danh sách. Gleason gộp 240 ô vuông thành từng nhóm, đếm số loại trong mỗi nhóm, rồi lấy trung bình [@gleason1922]. Đây là cả bảng. Một `plot` là một struct có hai trường: `area` là diện tích tính bằng m², và `species` là số loài trung bình:

```go file=examples/F6/c05aspen/main.go region=plots
plots := []plot{
    {1, 4.375}, {2, 5.817}, {3, 6.9}, {4, 7.6}, {5, 8.208},
    {6, 8.95}, {8, 9.667}, {10, 10.333}, {12, 11.25},
    {15, 12.25}, {16, 12}, {20, 12.917}, {24, 13.5},
    {30, 15.125}, {40, 16.167}, {60, 19.75}, {80, 20},
    {120, 23.5}, {240, 27},
}
```

Các nhóm 2 ô có trung bình 5,817 loài. Bây giờ hãy đọc bảng từ trên xuống và để ý mỗi lần diện tích tăng gấp đôi. Từ 1 đến \qty{2}{m^2}, số loài tăng 1,33 lần, còn từ 120 đến \qty{240}{m^2} thì tăng 1,15 lần. Ở giữa, phần lớn các lần gấp đôi cho một hệ số gần 1,25. Cứ mỗi lần diện tích tăng gấp đôi, số loài lại được nhân với gần như cùng một hệ số. Tập L8 nghiên cứu quy luật này dưới cái tên [[species-area-relationship>|quan hệ loài và diện tích]].

## Vì sao dùng logarit

"Cùng một hệ số cho mỗi lần gấp đôi" là điều khó thấy khi vẽ thẳng các con số, vì hình vẽ bị cong. Logarit tự nhiên biến nó thành một đường thẳng. Bạn chỉ cần một tính chất: khi một số được nhân với một hệ số nào đó, logarit của nó tăng thêm một bước cố định. Mỗi lần diện tích gấp đôi, logarit của nó tăng thêm 0,693, từ 1 lên 2 cũng như từ 120 lên 240. Vậy nếu mỗi lần gấp đôi cũng thêm một bước cố định vào logarit của số loài, các điểm sẽ nằm trên một đường thẳng. Trong Go, công cụ ấy là `math.Log`.

[[scatter-plot|Biểu đồ phân tán]] ở @fig:f6-05-aspen có logarit trên cả hai trục. Các điểm nằm gần một đường thẳng. Tập F4 đã cho bạn [[regression-line|đường hồi quy]] và quy tắc của nó, [[least-squares|bình phương tối thiểu]]: gọi $x$ và $y$ là hai phép đo, $\bar{x}$ và $\bar{y}$ là trung bình của chúng, thì độ dốc là

$$ b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad a = \bar{y} - b \bar{x}. $$

## Một hàm tìm đường thẳng

Công thức có hai tổng, nên nó trở thành một vòng lặp với hai ô, `top` (tử số) và `bottom` (mẫu số). `mean` là hàm ở @sec:a-list-of-species-in-a-slice.

```go file=examples/F6/c05aspen/main.go region=fit-line
// fitLine gives the line of least squares through some points.
func fitLine(xs, ys []float64) (slope, start float64, err error) {
    mx, errX := mean(xs)
    my, errY := mean(ys)
    if errX != nil || errY != nil || len(xs) != len(ys) {
        return 0, 0, fmt.Errorf("%d xs and %d ys", len(xs), len(ys))
    }
    top, bottom := 0.0, 0.0
    for i := range xs {
        dx := xs[i] - mx
        top += dx * (ys[i] - my)
        bottom += dx * dx
    }
    if bottom == 0 {
        return 0, 0, fmt.Errorf("all xs are equal, so no line")
    }
    slope = top / bottom
    return slope, my - slope*mx, nil
}
```

Ở đây các kết quả có tên. Chữ `start` thay cho $a$, độ cao của đường thẳng ở chỗ $x$ bằng 0. Hàm này cũng hỏi trước khi trả lời. Có giá trị nào không? Hai slice có dài bằng nhau không? Nếu mọi diện tích đều bằng nhau, `bottom` là 0, và không vẽ được đường nào. Khi ấy hàm nói rõ như vậy và không đưa ra con số nào.

Hãy làm vòng lặp này bằng tay một lần, với ba điểm nằm trên một đường thẳng: $x$ là 1, 2, 3 và $y$ là 5, 7, 9. Hai trung bình là 2 và 7. Qua ba vòng, `top` lần lượt giữ 2, 2, 4, còn `bottom` giữ 1, 1, 2. Độ dốc là 4 / 2 = 2, và điểm xuất phát là 7 - 2 × 2 = 3. Hãy thử lại ở điểm đầu tiên: 3 + 2 × 1 = 5.

## Cây cỏ của vùng đất dương rung

Giờ đến các ô vuông. Chương trình dựng hai slice chứa logarit rồi gọi `fitLine`. Cuối cùng, `math.Exp` làm ngược lại phép logarit, để câu trả lời lại là số loài.

```go file=examples/F6/c05aspen/main.go region=fit
logAreas, logSpecies := []float64{}, []float64{}
for _, p := range plots {
    logAreas = append(logAreas, math.Log(p.area))
    logSpecies = append(logSpecies, math.Log(p.species))
}
slope, start, err := fitLine(logAreas, logSpecies)
if err != nil {
    fmt.Println(err)
    return
}
fmt.Printf("slope %.3f, start %.3f\n", slope, start)
for _, area := range []float64{1, 240, 25e6} {
    species := math.Exp(start + slope*math.Log(area))
    fmt.Printf("%.0f m^2: %.1f species\n", area, species)
}
```

```text file=examples/F6/c05aspen/session.txt region=run
$ go run .
slope 0.333, start 1.559
1 m^2: 4.8 species
240 m^2: 29.5 species
25000000 m^2: 1390.7 species
```

::: example ex:f6-05-twice-the-area (Diện tích gấp đôi thì thêm bao nhiêu loài?)
Độ dốc là 0,333. Trên đường thẳng, mỗi lần diện tích gấp đôi, số loài được nhân với $2^{0.333} = 1.26$. Vậy đất rộng gấp đôi chỉ cho thêm khoảng một phần tư số loài, chứ không gấp đôi. Muốn có số loài gấp đôi, bạn cần đất rộng gấp tám, vì $8^{0.333} = 2.0$.
:::

Tiếp theo, hãy so đường thẳng với các số đếm. Với \qty{1}{m^2} nó nói 4,8, còn số đếm là 4,375. Với \qty{240}{m^2} nó nói 29,5, còn số đếm là 27.

Dòng cuối của kết quả là câu trả lời cho câu hỏi ở đầu chương: 1 391 loài trên \qty{25}{km^2}, tức là 25 triệu m². Có thể như vậy không? Bài báo có bảng số cũng có luôn câu trả lời. Vùng đất ấy rộng ít nhất \qty{25}{km^2}, và có chưa tới 100 loài, trong đó khoảng 80 loài đã được biết [@gleason1922]. Chương trình sai hơn mười lần.

::: figure fig:f6-05-aspen {fig=f6-05-aspen width=1 alt="Số loài theo diện tích, cả hai trục đều có bước mười lần. Mười chín chấm đi lên từ 4,4 loài ở 1 m² tới 27 loài ở 240 m², gần một đường liền nét. Đường ấy đi tiếp bằng đứt nét tới 25 triệu m², ở đó nó chỉ 1 391 loài. Một thanh ở cùng diện tích ấy kéo từ 80 đến 100 loài."}
19 hàng của bảng và đường thẳng của chương trình. Trong khoảng diện tích của các ô vuông (vùng tô màu), đường thẳng mô tả đúng cây cỏ. Ở \qty{25}{km^2}, nó nói 1 391 loài, còn bài báo cho biết chưa tới 100.
:::

Mã nguồn không có lỗi nào. Lỗi nằm ở câu hỏi. Nhóm ô lớn nhất rộng \qty{240}{m^2}, còn ta lại hỏi về một diện tích lớn gấp một trăm nghìn lần. Đây là [[extrapolation|ngoại suy]], và Tập F4 đã cảnh báo bạn về nó: ra ngoài khoảng của dữ liệu, đường thẳng chỉ là một phỏng đoán khoác áo của một kết quả. Một loài cây không thể vào danh sách nếu nó không mọc trong vùng. Đường thẳng không biết gì về vùng đất ấy.

Gleason viết bài báo chính là để nói điều này. Một năm trước đó, Olof Arrhenius công bố một công thức như vậy từ các ô vuông gần Stockholm [@arrhenius1921]. Gleason thử tin công thức ấy đến cùng: với một km² rừng thông, nó cho 33 000 loài. Hồi đó chưa có máy tính, mà sai lầm này đã có rồi.

Vậy mỗi khi in ra một đường thẳng, hãy ghi kèm khoảng đo: "0,333, từ các ô vuông rộng 1 đến \qty{240}{m^2}". Các hàng của bảng này còn lồng vào nhau: ô 1 m² là một phần của nhóm 2 m². Vì thế chúng không phải mười chín sự kiện độc lập, và ta không đưa ra khoảng tin cậy cho độ dốc.

## Bài thực hành: những ô vuông bằng dây

Bây giờ hãy đo mảnh đất của chính bạn, với những ô vuông nằm trong nhau như ở @fig:f6-05-lab-squares.

::: figure fig:f6-05-lab-squares {fig=f6-05-lab-squares width=1 alt="Năm ô vuông trên bãi cỏ có chung một góc cắm cọc, với các cạnh 0,25, 0,5, 1, 2 và 4 m. Những cây nhỏ có sáu hình dạng mọc bên trong. Một bảng ghi số loại mới của mỗi ô, 2, 1, 1, 1 và 1, và tổng cộng dồn 2, 3, 4, 5, 6."}
Năm ô vuông có chung một góc. Hãy tìm trong ô nhỏ nhất trước. Với mỗi ô lớn hơn, chỉ ghi những loại mới, rồi cộng dồn. Cây cỏ và số đếm trong hình này là tưởng tượng.
:::

::: lab lab:f6-05-species-and-area (Loài và diện tích trong công viên) {kind=home kit=kitchen adult=true hazard=1 minutes=90 replicates=3 number=45 people=none control="cũng những ô vuông ấy trên một loại đất thứ hai, ví dụ một bãi cỏ được cắt đều bên cạnh một dải đất không ai cắt"}
*Câu hỏi.* Khi diện tích tăng gấp bốn, số loại cây được nhân lên mấy lần?

*Dự đoán của bạn.* Hãy viết ra số loại cây mà bạn chờ đợi trong \qty{1}{m^2} và trong \qty{16}{m^2}.

::: safety
Hãy đi cùng một người nữa, cho người ở nhà biết bạn ở đâu và khi nào về, và chỉ đi khi trời sáng. Trẻ em đi cùng người lớn. Hãy chọn một công viên công cộng hoặc vườn nhà bạn, theo nội quy của công viên, và xin phép chủ đất trước khi bước vào đất riêng. Tránh xa đường xe chạy, sườn dốc và chỗ có nước. Có sấm thì về nhà, và đừng ở ngoài nắng gắt buổi trưa. Mang giày kín và quần dài để tránh ve, muỗi và gai, và xem kĩ da sau khi về. Nếu thấy ve bám, hãy làm theo hướng dẫn của cơ quan y tế nước bạn. Nhìn trước khi thò tay vào cỏ: để yên rắn, tổ côn trùng và chó, và tránh phân chó cùng mảnh thuỷ tinh vỡ. Không nếm bất kì cây nào, và đừng chạm vào cây mà bạn ngờ là gây ngứa hay bỏng rát. Cuối buổi hãy rửa tay.
:::

*Bạn cần.* \qty{17}{m} dây hoặc một thước dây dài, năm cái cọc hoặc hòn đá, một cây thước, giấy và bút chì, và điện thoại hoặc máy ảnh nếu có. Ở nhà thì cần chương trình của mục này.

*Các bước.*

1. Chọn một chỗ không có cây hiếm và không có tổ chim. Ghi ngày tháng và loại đất, ví dụ "bãi cỏ, được cắt".
2. Cắm một cái cọc ở một góc. Từ đó, đặt dây thành một ô vuông có cạnh \qty{0.25}{m}.
3. Tìm trong ô từ trên xuống. Dành cho mỗi loại cây một dòng trong danh sách. Không cần biết tên: "lá tròn, có lông" là đủ, kèm một hình vẽ nhỏ. Cùng một loại thì lần nào cũng phải mang cùng một tên.
4. Mở rộng ô vuông từ cùng góc ấy: \qty{0.5}{m}, \qty{1}{m}, \qty{2}{m}, \qty{4}{m}. Mỗi lần, tìm trong phần mới và chỉ ghi thêm những loại chưa có trong danh sách.
5. Làm lại các bước 2 đến 4 ở hai chỗ khác trên cùng loại đất, rồi ở ba chỗ trên loại đất thứ hai.
6. Với mỗi diện tích, lấy trung bình số loại cây của ba chỗ, làm riêng cho từng loại đất.
7. Chép chương trình vào một thư mục mới, đặt các diện tích và trung bình của bạn vào slice `plots`, rồi chạy. Bỏ diện tích \qty{25}{km^2} đi.

| Diện tích (m²) | Chỗ 1 | Chỗ 2 | Chỗ 3 | Trung bình |
| --- | --- | --- | --- | --- |
| 0,0625 | | | | |
| 0,25 | | | | |
| 1 | | | | |
| 4 | | | | |
| 16 | | | | |

*Các con số nói gì.* Nếu độ dốc của bạn là $b$, diện tích gấp bốn cho số loại cây gấp $4^b$ lần. Hãy so hai loại đất. Rồi vẽ các logarit ra giấy và xem các điểm có uốn cong không.

*Điều gì có thể sai.* Một ô không có cây nào thì không có logarit: `math.Log(0)` không cho một số dùng được, nên hãy ghi lại ô trống ấy và bắt đầu từ diện tích kế tiếp. Hai loại cỏ không có hoa có thể trông như một. Một cây nằm trên đường dây phải được tính là trong hay ngoài theo một quy tắc bạn đã viết ra từ trước.

*Cách khác.* Nếu không ra ngoài được, hãy dùng ảnh của một mảnh đất, do bạn tự chụp thẳng từ trên xuống và có một cây thước trong ảnh. Vẽ các ô vuông lên bản in. Những cây nhỏ nằm dưới cây khác sẽ bị thiếu, nên đừng trộn hai cách đo trong một đường thẳng.

*Để lại nơi ấy như cũ.* Mang dây, cọc và mọi rác về. Không hái và không đào gì cả. Danh sách thì ở lại với bạn. Đừng công bố chỗ mọc của một cây hiếm hay chỗ ở của bạn.

*Tiếp theo.* Hãy trở lại đúng chỗ ấy vào một mùa khác. Phần nào của câu trả lời đã thay đổi? (Bộ sách này chưa thử bài thực hành này ở ngoài trời.)
:::
