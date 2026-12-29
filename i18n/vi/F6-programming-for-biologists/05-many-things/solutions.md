---
title: Lời giải
source: content/F6-programming-for-biologists/05-many-things/solutions.md
source_hash: "8bd1ef5a"
translator: agent:f6-ch05
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-05-ready
1. Số 5. Go đếm từ 0, nên sáu chữ cái mang các số từ 0 đến 5.
2. Nó vẫn giữ số 5. Hàm nhận một bản sao của con số.
3. Hàm không làm được việc của nó, và lỗi ấy nói vì sao. Không được dùng kết quả kia.
4. Tổng bình phương các khoảng cách theo chiều dọc giữa các điểm và đường thẳng.
:::

## Tự kiểm

::: answer chk:f6-05-numbers-of-boxes
Ô cuối mang số 11, và ô đầu mang số 0. Với `seeds[12]`, chương trình dừng lại với dòng `index out of range [12] with length 12`.
:::

::: answer chk:f6-05-empty-start
Trước vòng lặp: `heavy := []string{}`, một hàng không có ô nào. Trong vòng lặp, sau câu hỏi về khối lượng: `heavy = append(heavy, name)`.
:::

::: answer chk:f6-05-shared-or-not
Cả hai giữ số 7, vì chỉ có một hàng với hai cái tên. Với `second := make([]int, 3)` và `copy(second, first)`, `first[0]` vẫn là 3 còn `second[0]` giữ 7.
:::

::: answer chk:f6-05-part-by-numbers
`days[0:7]` có các ô 0 đến 6, tức các ngày 1 đến 7. `days[7:14]` có các ô 7 đến 13, tức các ngày 8 đến 14. Mỗi đoạn có 7 ô: số thứ hai trừ số thứ nhất.
:::

::: answer chk:f6-05-two-zeros
Dòng đọc map. Nếu bên trái chỉ có một cái tên, như `n := counts["great egret"]`, thì số 0 có thể nghĩa là loài chim ấy chưa bao giờ có trong danh sách. Với `n, ok :=`, chương trình phân biệt được.
:::

::: answer chk:f6-05-which-form
Ví dụ `type plant struct` với các trường `species string`, `heightCentimetres float64` và `flowers bool`.
:::

::: answer chk:f6-05-question-in-the-loop
Hai hàng: hai con chim cánh cụt Adélie nặng 3750 và \qty{3800}{g}. Con quai mũ nặng \qty{3500}{g}, ít hơn 3600, còn hai con kia là Gentoo.
:::

::: answer chk:f6-05-heaviest-first
Đổi chỗ hai bên: `return cmp.Compare(b.mass, a.mass)`. Bây giờ hàm cho một số nhỏ hơn 0 khi `a` là con nặng hơn.
:::

## Nhớ lại

::: answer chk:f6-05-recall
1. Nó làm từng chỉ dẫn đúng như đã viết. Nó không lấp chỗ thiếu và không đoán.
2. Một `float64` giữ một số với khoảng 16 chữ số, dưới dạng luỹ thừa của hai, và 0,1 không phải là một số như thế. Một phần dư nhỏ còn sót lại.
3. 25 vòng, với `i` từ 0 đến 24.
4. Trong chú thích ngay trước hàm, mở đầu bằng tên của hàm và nói hàm cho gì, khi nào nó trả về lỗi.
5. Trình biên dịch thấy đoạn chữ `"12"` ở chỗ cần một số. Nó không thấy một khối lượng tính bằng kg nằm trong ô dành cho g.
6. Vì bản ghi gốc là thứ duy nhất cho thấy đã đo được gì, và từ nó có thể làm lại mọi bước sau.
7. Một phỏng đoán bên ngoài khoảng của dữ liệu. Ở đó đường thẳng không có thông tin gì.
:::

## Bài tập

::: answer exr:f6-05-boxes-and-numbers
1: 4. 2: 9. 3: chương trình dừng lại vì số ô nằm ngoài hàng. 4: một slice có 15 và 9. 5: 20.
:::

::: solution exr:f6-05-boxes-and-numbers
Sau `append`, hàng là 12, 15, 9, 20 với các số 0 đến 3. Vậy không có ô 4. Đoạn `[1:3]` có ô 1 và ô 2, không lấy ô 3. `len(heights)-1` là 3, số của ô cuối.
:::

::: answer exr:f6-05-card-by-hand
Cuối cùng tấm thẻ có bee 4 và moth 2. `n` là 0 và `ok` là `false`.
:::

::: solution exr:f6-05-card-by-hand
Sau dòng 1: bee 4, fly 1. Sau dòng 2: bee 4, fly 1, moth 2, vì một cái tên chưa có hàng được tính là 0, và 0 + 2 là 2. Sau dòng 3: bee 4, moth 2. Dòng thứ tư hỏi một cái tên giờ không còn hàng, nên nó cho 0 và `false`.
:::

::: answer exr:f6-05-which-container
1 slice, 2 map, 3 struct, 4 slice gồm các struct, 5 map có giá trị là các slice.
:::

::: solution exr:f6-05-which-container
1: `[]float64` với 24 giá trị, vì các giờ có thứ tự. 2: `map[string]int`. 3: một struct có một `string`, một `float64` và một `int`. 4: một slice gồm các struct ấy. 5: `map[string][]float64`. Giá trị của một map có thể là một slice, và `lengths[name] = append(lengths[name], cm)` làm một hàng dài ra.
:::

::: answer exr:f6-05-eight-times
Khoảng 120 loại. Bạn sẽ từ chối các diện tích nằm xa ngoài khoảng 0,1 đến 50 hecta.
:::

::: solution exr:f6-05-eight-times
$16^{0.25} = 2$, vì 2 × 2 × 2 × 2 = 16. Vậy diện tích gấp mười sáu cho số loại gấp đôi, $60 \times 2 = 120$. Với một m², hay với cả một đất nước, đường thẳng không nói gì.
:::

::: answer exr:f6-05-strange-names
1: dove, sparrow, egret. 2: nó cho mỗi cái tên một lần, theo thứ tự lần đầu nhìn thấy. 3: thứ tự khi đi dọc theo một map không cố định.
:::

::: solution exr:f6-05-strange-names
1. Tấm thẻ giữ dove sau vòng 1, rồi dove và sparrow sau vòng 2. Vòng 3 không đổi gì. Sau vòng 4 nó giữ dove, sparrow và egret, và vòng 5 không đổi gì. Một chương trình với hàng này đã in `3 [dove sparrow egret]`.
2. Nó lập danh sách loài của một chuyến đi, loài thấy trước đứng trước. Các tên tốt hơn: `firstSeen` (thấy lần đầu), `seen` (đã thấy), `sightings` (các lần thấy), `species` (loài).
3. Đi dọc theo map cũng cho các tên ấy, nhưng thứ tự có thể đổi từ lần chạy này sang lần chạy khác. Slice giữ thứ tự của những lần thấy đầu tiên.
:::

::: answer exr:f6-05-spoiled-record
1: 5 và 0. 2: hàng của bên gọi đã bị sắp xếp, nên mất dấu các ngày. 3: hãy sắp xếp một bản sao.
:::

::: solution exr:f6-05-spoiled-record
1. Hàng đã sắp xếp là 0, 3, 4, 5, 7, 9, 12, và giá trị đứng giữa là 5. `slices.Sort` làm trên hàng của bên gọi, nên ô 0 của `week` giờ giữ số 0.
2. Bảng không còn cho biết ngày nào có số đếm nào. Sẽ không ai nhận ra ngay, vì trung vị vẫn đúng.
3. Cần ba dòng để sắp xếp trên bản sao: `sorted := make([]int, len(xs))`, rồi `copy(sorted, xs)`, rồi `slices.Sort(sorted)`. Hãy lấy giá trị đứng giữa của `sorted`. Chương trình đã sửa in ra 5 và 4.
:::

::: answer exr:f6-05-heavy-birds
4 con chim, chiều dài cánh chèo trung bình \qty{202}{mm}.
:::

::: solution exr:f6-05-heavy-birds
Bắt đầu với `flippers := []float64{}`. Trong vòng lặp, hỏi `if b.mass > 3700` rồi viết `flippers = append(flippers, b.flipper)`. Sau vòng lặp: `m, err := mean(flippers)`. Làm bằng tay, các con chim nặng 3750, 4500, 3800 và \qty{5700}{g} được giữ lại. Cánh chèo của chúng dài 181, 211, 186 và \qty{230}{mm}, tổng là 808, và một phần tư của tổng là 202. Chương trình đã in ra 4 con chim và 202.
:::

::: answer exr:f6-05-commonest-first
Đặt các hàng của map vào một slice gồm các struct nhỏ, rồi sắp xếp slice theo số đếm.
:::

::: solution exr:f6-05-commonest-first
Mô tả một kiểu `line` có các trường `name string` và `count int`. Đi dọc theo map bằng `for name, count := range counts` và viết `lines = append(lines, line{name, count})`. Sắp xếp bằng `slices.SortFunc(lines, mostFirst)`, trong đó `mostFirst(a, b line) int` trả về `cmp.Compare(b.count, a.count)`. Với bốn con chim sẻ, hai con cu gáy và một con cò ngàng lớn, chương trình đã in `[{tree sparrow 4} {spotted dove 2} {great egret 1}]`. Hai loài có cùng số đếm có thể đứng theo thứ tự nào cũng được.
:::

::: answer exr:f6-05-smaller-squares
1: 11 hàng. 2: độ dốc 0,366, và 33,5 loài. 3: cao hơn khoảng 24 %.
:::

::: solution exr:f6-05-smaller-squares
1. Trong vòng lặp qua các ô đất, viết `if p.area > 16 { continue }` trước hai dòng có `append`. Các hàng từ 1 đến \qty{16}{m^2} là 11 hàng.
2. Chương trình đã in độ dốc 0,366 và 33,5 loài cho \qty{240}{m^2}.
3. $33.5 / 27 = 1.24$, vậy dự báo cao hơn 24 % sau một bước 15 lần. Chỗ chênh lớn dần theo khoảng cách, và bước từ \qty{16}{m^2} tới \qty{25}{km^2} là hơn một triệu lần. Đường thẳng này cho khoảng 2 300 loài.
:::

::: answer exr:f6-05-claim-of-the-program
Câu hỏi quan trọng nhất là về khoảng đo: các bạn biết gì về những diện tích lớn hơn \qty{100}{m^2}?
:::

::: solution exr:f6-05-claim-of-the-program
Ví dụ: Từ các danh lục và bộ sưu tập, cả vùng này có bao nhiêu loài đã được biết? Đường thẳng đã được kiểm tra trên khoảng nào, và các bạn có thử nó trên một diện tích lớn hơn mà đáp án đã biết không? Các ô đất được đặt như thế nào? Thung lũng lớn gấp 400 000 lần ô đất lớn nhất. Khớp tốt nói rằng đường thẳng mô tả đúng các ô đất, và nó không nói gì về vùng nằm giữa \qty{100}{m^2} và \qty{40}{km^2}. Các ô vuông của Gleason cũng khớp tốt, mà dự báo cao hơn sự thật hơn mười lần [@gleason1922].
:::

::: answer exr:f6-05-append-surprise
Nó in `[4 7 100 9]`. Giá trị 5 của ngày thứ ba đã mất. Khi hàng chỉ có hai giá trị, `week` vẫn giữ 4 và 7.
:::

::: hint exr:f6-05-append-surprise
Hãy vẽ chiếc hộp nhỏ của `firstDays`: nó ghi 2 ô, nhưng hàng bên dưới có bốn ô. Phía sau ô thứ hai có ô nào mà `append` dùng được không? Trong trường hợp thứ hai thì không, nên `append` phải lấy một hàng mới. Để sửa, trước hết hãy tạo một hàng riêng của bạn, chép hai giá trị vào đó, rồi nối thêm vào hàng ấy. Chương trình đã sửa của sách in ra `[4 7 5 9]`.
:::

::: answer exr:f6-05-other-line
Nó cho 1,7 loài với \qty{1}{m^2}, 24,6 với \qty{240}{m^2} và 72,8 với \qty{25}{km^2}. Nó đến gần hơn với cả vùng đất. So với các số đếm ở 1 và \qty{240}{m^2}, hai đường lệch gần như nhau ở đầu lớn, còn ở đầu nhỏ thì đường thứ hai lệch nhiều hơn hẳn.
:::

::: hint exr:f6-05-other-line
Hãy nối `p.species` thay cho `math.Log(p.species)`, và bỏ `math.Exp` ở cuối, vì câu trả lời đã là số loài. Bài báo cho 56 loài với cả vùng đất, vì nó lấy độ dốc từ hai đầu của bảng chứ không phải từ cả 19 điểm. Vậy hai phương pháp tốt trên cùng một bảng cho 56 và 73. Bạn cần gì thêm: những nơi khác, những ô lớn hơn, và một dự báo được viết ra trước khi đếm?
:::
