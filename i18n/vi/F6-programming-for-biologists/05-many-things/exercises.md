---
title: Bài tập
source: content/F6-programming-for-biologists/05-many-things/exercises.md
source_hash: "189521a0"
translator: agent:f6-ch05
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ. Hãy đoán trên giấy trước khi chạy bất cứ thứ gì. Các con số là tưởng tượng, trừ khi bài nêu nguồn.

::: exercise exr:f6-05-boxes-and-numbers {level=1 kind=computation}
Một chương trình có `heights := []int{12, 15, 9}` rồi `heights = append(heights, 20)`. Hãy nói mỗi biểu thức sau cho gì, hoặc hỏng ở đâu.

1. `len(heights)`
2. `heights[2]`
3. `heights[4]`
4. `heights[1:3]`
5. `heights[len(heights)-1]`
:::

::: exercise exr:f6-05-card-by-hand {level=1 kind=computation}
Một map bắt đầu với `counts := map[string]int{"bee": 3, "fly": 1}`, trong đó bee là ong và fly là ruồi. Rồi máy làm bốn dòng: `counts["bee"]++`, `counts["moth"] += 2` (moth là bướm đêm), `delete(counts, "fly")` và `n, ok := counts["fly"]`. Hãy vẽ tấm thẻ sau mỗi dòng trong ba dòng đầu. `n` và `ok` là gì?
:::

::: exercise exr:f6-05-which-container {level=1 kind=context}
Slice, map hay struct? Hãy chọn một thứ cho mỗi câu, hoặc hai thứ đi cùng nhau, và viết kiểu dữ liệu.

1. Nhiệt độ của một cái ao, mỗi giờ một lần trong một ngày.
2. Với mỗi loại cây trên một con phố, có bao nhiêu cây.
3. Một chiếc lá với loài, chiều dài tính bằng cm và số răng cưa của nó.
4. Các lá của cả một cây, mỗi lá như ở câu 3.
5. Với mỗi loài, mọi chiều dài lá đã đo.
:::

::: exercise exr:f6-05-eight-times {level=1 kind=estimation}
Một khu rừng rộng một hecta có 60 loại cây. Độ dốc của đường thẳng cho rừng vùng này là khoảng 0,25, tìm được từ các diện tích 0,1 đến 50 hecta. Hãy nhẩm số loại cây cho 16 hecta. Với diện tích nào bạn sẽ từ chối trả lời?
:::

::: exercise exr:f6-05-strange-names {level=2 kind=data}
Một đồng nghiệp để lại hàm này, và các cái tên chẳng nói lên điều gì.

```go file=examples/F6/c05sol7/main.go region=strange
func f(xs []string) []string {
    m := map[string]bool{}
    ys := []string{}
    for _, x := range xs {
        if !m[x] {
            m[x] = true
            ys = append(ys, x)
        }
    }
    return ys
}
```

1. Hàm cho gì với hàng dove, sparrow, dove, egret, sparrow? Hãy làm bằng tay, với tấm thẻ `m` sau mỗi vòng.
2. Hãy nói trong một câu hàm này làm gì cho một nhà sinh học, và đặt tên tốt hơn cho `f`, `m`, `xs` và `ys`.
3. Vì sao cuối cùng nó không đi dọc theo map? Mọi cái tên đều ở đó cả.
:::

::: exercise exr:f6-05-spoiled-record {level=2 kind=data}
Hàm này cho giá trị đứng giữa của một hàng, mà Tập F4 gọi là trung vị, khi số giá trị là số lẻ.

```go file=examples/F6/c05sol8/main.go region=middle
func middle(xs []int) int {
    slices.Sort(xs)
    return xs[len(xs)/2]
}
```

Slice `week` giữ số chim sẻ của bảy ngày: 4, 7, 5, 9, 12, 0, 3. Chương trình in `middle(week)`, rồi in `week[0]`, số đếm của ngày đầu tiên.

1. Hãy đoán hai con số.
2. Giá trị đứng giữa thì đúng. Vậy sai ở đâu, và ai sẽ nhận ra?
3. Hãy sửa hàm.
:::

::: exercise exr:f6-05-heavy-birds {level=2 kind=context}
Hãy sửa chương trình ở @sec:a-table-of-structs để nó giữ lại chiều dài cánh chèo của mọi con chim nặng hơn \qty{3700}{g}, rồi in ra có bao nhiêu con và chiều dài cánh chèo trung bình của chúng. Hãy dùng hàm `mean`. Trước hết hãy tính bằng tay từ năm con chim.
:::

::: exercise exr:f6-05-commonest-first {level=2 kind=context}
Bảng đếm ở @sec:a-map-from-name-to-count in các tên theo thứ tự chữ cái. Hãy làm cho nó in loài chim gặp nhiều nhất trước. Không thể sắp xếp một map, vậy bạn đặt các hàng vào đâu? Gợi ý: một struct nhỏ có một cái tên và một số đếm.
:::

::: exercise exr:f6-05-smaller-squares {level=2 kind=data}
Có người chỉ có các ô rộng không quá \qty{16}{m^2} trong bảng ở @sec:species-and-area-by-program.

1. Hãy sửa chương trình để nó bỏ các ô lớn hơn. Còn lại bao nhiêu hàng?
2. Độ dốc và số loài cho \qty{240}{m^2} thành bao nhiêu? Số đếm là 27.
3. Dự báo cao hơn số đếm bao nhiêu %? Bước từ 16 đến \qty{240}{m^2} là một hệ số 15. Bạn chờ đợi gì với bước tới \qty{25}{km^2}?
:::

::: exercise exr:f6-05-claim-of-the-program {level=2 kind=context}
Một tờ báo viết: "Một chương trình máy tính cho thấy khu rừng trong thung lũng, rộng \qty{40}{km^2}, có 2 300 loài cây. Các nhà nghiên cứu đã vẽ một đường thẳng qua các ô đất rộng tới \qty{100}{m^2}, và đường thẳng khớp gần như hoàn hảo." Hãy viết ba câu hỏi cho các nhà nghiên cứu. Câu nào quan trọng nhất, và vì sao việc khớp tốt không trả lời được nó?
:::

::: exercise exr:f6-05-append-surprise {level=3 kind=data}
Hãy đoán kết quả của đoạn này, chạy nó, và giải thích bằng một hình vẽ các ô.

```go file=examples/F6/c05sol3/main.go region=part
week := []int{4, 7, 5, 9}
firstDays := week[:2]
firstDays = append(firstDays, 100)
fmt.Println(week)
```

Rồi đổi dòng đầu của đoạn thành một hàng chỉ có hai giá trị, 4 và 7, chạy lại, và giải thích chỗ khác nhau. Cuối cùng, hãy viết cách sửa dùng được cho cả hai trường hợp.
:::

::: exercise exr:f6-05-other-line {level=3 kind=data}
Gleason đề nghị một đường thẳng khác cho các ô vuông: lấy chính số loài, chứ không phải logarit của nó, vẽ theo logarit của diện tích.

1. Hãy sửa chương trình để nó tìm đường thẳng này. Chỉ một trong hai slice thay đổi.
2. Đường thẳng nói gì cho \qty{1}{m^2}, cho \qty{240}{m^2} và cho \qty{25}{km^2}?
3. Bài báo cho biết vùng đất có chưa tới 100 loài, với khoảng 80 loài đã biết. Đường nào đến gần hơn? Đường nào gần các số đếm ở 1 và \qty{240}{m^2} hơn?
4. Điều này có chứng minh rằng đường thứ hai là quy luật đúng không? Hãy nói bạn cần thấy gì thêm.
:::
