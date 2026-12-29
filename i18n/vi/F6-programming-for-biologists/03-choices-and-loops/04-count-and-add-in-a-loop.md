---
title: Đếm và cộng trong vòng lặp
source: content/F6-programming-for-biologists/03-choices-and-loops/04-count-and-add-in-a-loop.md
source_hash: "e5712621"
translator: agent:f6-ch03
reviewed_by: ""
---

Hãy thả từng hạt đậu một vào cái bát đặt trên cân nhà bếp. Con số trên màn hình tăng dần: 200, 493, 879. Nó không cho bạn biết khối lượng của từng hạt, và nó không nhớ các hạt. Nó giữ một con số, tổng cho tới lúc này. Một vòng lặp có thể làm đúng như thế với một ô.

Hãy cộng bốn hạt đầu trong ngăn kéo bịa ra của chúng ta: 200, 293, 386 và 479 mg. Trước hạt đầu tiên, bát còn trống, nên ô bắt đầu từ 0.

| Vòng | `seed` | `massMilligrams` | dòng `sum += massMilligrams` làm gì | `sum` lúc này |
| --- | --- | --- | --- | --- |
| trước đó | chưa có | chưa có | chưa làm gì | 0 |
| 1 | 0 | 200 | 0 + 200 | 200 |
| 2 | 1 | 293 | 200 + 293 | 493 |
| 3 | 2 | 386 | 493 + 386 | 879 |
| 4 | 3 | 479 | 879 + 479 | 1358 |

Dấu mới `+=` nghĩa là: lấy cái đang có trong ô bên trái, cộng thêm cái đứng bên phải, rồi đặt kết quả trở lại vào ô. Dòng `sum += massMilligrams` là cách viết ngắn của `sum = sum + massMilligrams`. Trong toán học, điều đó sẽ vô nghĩa. Trong chương trình, nó là một mệnh lệnh: trước hết tính vế phải với giá trị cũ, rồi cất kết quả đi.

Trung bình là tổng chia cho số hạt, như trong F4:

$$ \bar{x} = \frac{200 + 293 + 386 + 479}{4} = \frac{1358}{4} = 339.5. $$

Bạn sẽ thường dùng khuôn mẫu này:

::: algorithm alg:f6-03-count-and-add (Đếm và cộng)
1. Trước vòng lặp, tạo một ô cho mỗi kết quả và đặt giá trị ban đầu vào đó, 0 cho một số đếm hoặc một tổng.
2. Trong vòng lặp, mỗi vòng nhìn một thứ. Hỏi xem nó có được tính không. Nếu có, cộng vào ô: 1 cho số đếm, giá trị của nó cho tổng.
3. Sau vòng lặp, dùng ô ấy: in ra, hoặc lấy tổng chia cho số đếm.
:::

Đây là trung bình của cả mười nghìn hạt đậu.

```go file=examples/F6/c03mean/main.go region=loop
const seeds = 10000
sum := 0
for seed := range seeds {
    massMilligrams := 200 + seed*93%301
    sum += massMilligrams
}
mean := float64(sum) / seeds
fmt.Println("sum: ", sum, "mg")
fmt.Printf("mean: %.2f mg\n", mean)
```

```text file=examples/F6/c03mean/session.txt region=run
$ go run .
sum:  3499923 mg
mean: 349.99 mg
```

Kết quả có hợp lí không? Các khối lượng trải đều từ 200 đến 500 mg, nên điểm giữa là \qty{350}{mg}, và trung bình chỉ cách nó một sợi tóc.

## Cái ô bị làm rỗng trong mỗi vòng

Bây giờ là lỗi mà gần như người mới học nào cũng mắc một lần. Trong bản này, một dòng đã trượt sang chỗ sai:

```go file=examples/F6/c03falsemean/main.go region=loop
for seed := range seeds {
    sum = 0
    massMilligrams := 200 + seed*93%301
    sum += massMilligrams
}
```

```text file=examples/F6/c03falsemean/session.txt region=run
$ go run .
sum:  318 mg
mean: 0.03 mg
```

Chương trình đã chạy, và trên màn hình không có gì nói rằng các con số sai. Nhưng hạt nhẹ nhất nặng 200 mg, và trung bình không thể nhỏ hơn giá trị nhỏ nhất.

@fig:f6-03-sum-boxes cho thấy điều đã xảy ra. Dòng `sum = 0` làm rỗng ô ở đầu mỗi vòng. Thế là ô quên hết, và cuối cùng nó chỉ còn giữ hạt cuối, 318 mg.

::: figure fig:f6-03-sum-boxes {fig=f6-03-sum-boxes width=1 alt="Hai hàng ô, mỗi hàng có bốn vòng, nằm dưới bốn hạt đậu với khối lượng 200, 293, 386 và 479. Ở hàng trên, làm rỗng một lần, trước vòng lặp, ô sum chứa 200, 493, 879 và 1358. Ở hàng dưới, làm rỗng trong mỗi vòng, nó chứa 200, 293, 386 và 479."}
Vẫn bốn hạt ấy, và một dòng ở hai chỗ.
:::

Làm sao bạn bắt được lỗi này khi không biết phải nhìn vào đâu? Hãy chạy vòng lặp trên bốn hạt mà bạn đã biết câu trả lời: 1358. Chương trình sai cho 479. Một trường hợp nhỏ mà bạn đã tính bằng tay là phép thử tốt nhất, và Chương 6, Kiểm thử, biến nó thành thói quen.

::: check chk:f6-03-before-inside-after
Bạn cần khối lượng trung bình của riêng các hạt nặng, những hạt trên 350 mg. Bạn cần những ô nào? Với mỗi dòng, hãy nói nó đứng trước vòng lặp, trong vòng lặp, trong `if`, hay sau vòng lặp.
:::

## Hãy làm vòng lặp

Hoạt động này để bạn cảm nhận một vòng lặp làm bao nhiêu việc.

::: lab lab:f6-03-bean-loop (Hãy làm vòng lặp) {kind=home kit=kitchen hazard=0 minutes=35 replicates=5 control="cùng 60 hạt đậu ấy trong mỗi lần chạy, và một lần chạy chỉ đếm hết các hạt mà không hỏi gì" people=none}
*Câu hỏi.* Bạn xử lí 60 hạt đậu với một câu hỏi, năm lần liền. Lần nào bạn cũng đếm được cùng một số chứ?

*Dự đoán của bạn.* Viết ra hai con số trước khi bắt đầu: bao nhiêu trong 60 hạt sẽ dài hơn giới hạn của bạn, và số đếm lớn nhất và nhỏ nhất của bạn sẽ chênh nhau bao nhiêu.

::: safety
Hạt đậu khô nhỏ và cứng. Hãy để xa trẻ dưới bốn tuổi và vật nuôi, vì chúng có thể bị hóc. Không ăn hạt đậu khô còn sống: chúng có thể làm bạn bị bệnh. Hãy nhặt những hạt rơi xuống sàn, vì người ta có thể trượt chân trên chúng.
:::

*Bạn cần.* Khoảng 60 hạt đậu khô cùng một loại, một thước kẻ có vạch milimét, một dải bìa, một cái cốc, một cái đĩa, giấy và bút chì. Nếu không có đậu, hãy dùng cúc áo hoặc nui khô.

*Các bước.*

1. Đếm các hạt một lần mà không hỏi gì. Viết con số xuống. Đây là đối chứng của bạn.
2. Đo năm hạt và chọn một giới hạn gần khoảng giữa, ví dụ \qty{13}{mm}. Đánh dấu chiều dài này lên dải bìa.
3. Viết chương trình của bạn ra giấy: lấy một hạt từ cốc, áp nó vào vạch, gạch một nét nếu nó dài hơn, đặt nó lên đĩa, quay lại. Hãy quyết định ngay bây giờ bạn làm gì với một hạt dài đúng bằng vạch.
4. Vẽ hai ô, `seen` (đã xem) và `long` (dài). Làm chậm với năm hạt đầu. Sau mỗi hạt, viết giá trị mới vào các ô và gạch bỏ giá trị cũ.
5. Làm tiếp tới hạt cuối bằng cách gạch nét. Viết `seen` và `long` xuống.
6. Đổ tất cả các hạt trở lại cốc, trộn đều, và làm lại cả lượt thêm bốn lần nữa.

| Lần chạy | seen | long | Số hạt mà bạn không chắc |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

*Phân tích.* `seen` có như nhau trong mọi lần chạy và bằng đối chứng không? Giá trị lớn nhất và nhỏ nhất của `long` cách nhau bao xa? Hãy so khoảng cách này với số hạt mà bạn không chắc.

*Điều gì có thể sai.* Rất dễ quên một nét gạch, hoặc gạch hai lần, nên `seen` có thể khác nhau. Những hạt gần giới hạn đổi bên, vì mắt bạn và góc đặt hạt không giống nhau mỗi lần.

*Dọn dẹp.* Cho đậu trở lại túi để dùng trong bếp, hoặc đem gieo. Không có gì phải vứt đi.

*Tiếp theo.* Chọn một giới hạn mà không hạt nào ở gần, rồi làm lại. `long` có còn thay đổi không?
:::

Trong một chương trình, loại lỗi thứ nhất không còn: máy không bỏ sót nét nào. Loại thứ hai vẫn ở lại, vì một cái cân cũng có chỗ không chắc ở gần giới hạn, và có thêm một loại thứ ba. Nếu quy tắc của bạn sai, cả mười nghìn hạt đều bị xử lí sai, và sai theo cùng một cách.
