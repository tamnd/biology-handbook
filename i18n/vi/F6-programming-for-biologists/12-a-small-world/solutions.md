---
title: Lời giải
source: content/F6-programming-for-biologists/12-a-small-world/solutions.md
source_hash: "8fff6412"
translator: agent:f6-ch12
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-12-ready
1. Một. `clean` và `raw` là hai cái tên của cùng một hàng ô nhớ.
2. Cùng một số mầm.
3. Bạn đã tính nó bằng tay, nên nó cho thấy hàm có trả về đúng điều phải trả về hay không.
4. Một trong hai giá trị `true` và `false`.
5. Bạn chờ đợi 5 hạt. Con số sẽ khác nhau từ mẫu này sang mẫu khác, và chỉ trung bình của nhiều mẫu mới gần 5.
:::

## Tự kiểm tra

::: answer chk:f6-12-corner-of-a-square
Mỗi ô trong bốn ô có ba hàng xóm sống, nên cả bốn vẫn sống. Một ô trống cạnh khối chạm vào nhiều nhất hai ô của nó, quá ít để trở thành sống. Khối ấy trông vẫn thế sau mỗi bước.
:::

::: answer chk:f6-12-rule-with-chance
Hai trong sáu hàng xóm màu xanh, vậy không quá một nửa số hàng xóm cùng màu với nó. Xác suất 0,01 được áp dụng. Chương trình rút một số từ 0 đến 1 bằng `rng.Float64()` và đổi màu nếu số ấy nhỏ hơn 0,01.
:::

::: answer chk:f6-12-without-its-top
Ở bước 3, khối sáu ô trở thành một vòng sáu ô: hai ô ở trên, một ô bên trái, một ô bên phải, hai ô ở dưới. Mỗi ô ấy có hai hàng xóm sống, và không ô trống nào có đúng ba. Vậy cái vòng ở lại mãi mãi. Bớt một ô, và không còn gì di chuyển.
:::

::: answer chk:f6-12-end-of-the-world
Nó không đi tiếp. Một ô ở cạnh có 5 hàng xóm và một ô ở góc có 3, vì `max` và `min` trong hai vòng lặp bỏ qua những gì nằm ngoài. Vì thế hình ấy không thể tự dựng lại ở đó. Trên 6 nhân 6 ô, tàu lượn kết thúc thành một khối hai nhân hai ở góc, và khối này đứng yên.
:::

::: answer chk:f6-12-faster-film
Với 1/2, đàn ốc ăn 10 ô và $200 \times 0.1 = 20$ ô mọc lại, nên màu xanh tăng lên. Với 2/3, chúng ăn khoảng 13,3 ô, và một phần mười của 133,3 ô trống mọc lại, cũng là 13,3. Vậy 2/3 có thể giữ nguyên. Ốc bò vẫn gặp lại vết của chính mình, nên chúng để lại nhiều màu xanh hơn.
:::

::: answer chk:f6-12-jump-above-half
Ô ấy cho một bữa ăn, dành cho con ốc tới trước. Con thứ hai thấy ô đã trống. Vì vậy đàn ốc ăn ít hơn một chút so với ước lượng, và tỉ lệ xanh bị đẩy lên.
:::

::: answer chk:f6-12-single-copy
Tỉ lệ lúc đầu là 1/12, và xác suất cố định cũng vậy. Bạn chờ đợi khoảng 833 trong 10 000 hòn đảo. Trong 11 trên 12 trường hợp còn lại, biến thể mới lại mất đi. Đó là số phận của phần lớn các biến thể trung tính mới, và điều này không nói lên điều gì xấu về chúng.
:::

::: answer chk:f6-12-larger-island
Xác suất là $300/1200 = 0.25$, giống như trên hòn đảo có 12 bản sao. Khác biệt nằm ở nhịp độ: từ thế hệ này sang thế hệ sau, tỉ lệ thay đổi ít hơn nhiều, và phải lâu hơn nhiều mới chỉ còn một biến thể.
:::

::: answer chk:f6-12-mirror-the-blinker
Nó bị xoay nửa vòng. Thế giới được đọc ngược theo cả hai hướng, và một đèn nháy trông vẫn thế sau nửa vòng xoay. Vậy mọi điều đã xảy ra ở phía trên và bên trái giờ xảy ra ở phía dưới và bên phải.
:::

::: answer chk:f6-12-put-in-or-came-out
Được đưa vào: điều 1, xác suất `regrow`, và điều 3, mép kính trong `walk`. Tự sinh ra: điều 2 và 4. Không dòng nào của chương trình nói về các dải hay về trung bình trên tấm kính.
:::

::: answer chk:f6-12-work-by-hand
Một ngày có 86 400 giây, và $4000000 / 86400 \approx 46$ ngày. Trong một bộ có $107 \times 32 = 3424$ bản sao, trong 1 000 bộ có 3 424 000. Nhân với 19 thế hệ được 65 056 000 lần rút.
:::

## Nhớ lại

::: answer chk:f6-12-recall
1. Một ô sống vẫn sống khi có hai hoặc ba hàng xóm sống. Một ô trống thành ô sống khi có đúng ba.
2. Mọi ô phải được xét ở cùng một thời điểm. Trong lưới cũ, máy sẽ đếm cả những hàng xóm mà nó đã thay đổi rồi.
3. Phương thức làm việc trên chính con ốc. Không có dấu sao, nó sẽ thay đổi một bản sao.
4. Giả định rằng một con ốc gặp một ô xanh với xác suất bằng tỉ lệ xanh của cả tấm kính. Một con ốc bò gặp lại vết của chính nó.
5. 1/4, và 1/4.
6. Hai cách bất kì trong số này: chơi một trường hợp nhỏ bằng tay, xoay thế giới, đổi chỗ hoặc đổi thứ tự, đặt các con số sao cho biết trước kết cục, so với một ước lượng hoặc một chứng minh.
7. Ví dụ: nó có cho đúng trạng thái của từng vảy riêng lẻ không, hoặc có cho đúng con số trong một thí nghiệm mà ta chưa lấy con số nào từ đó không?
8. Bằng `rng.Perm(100)`. Ngày mai, bạn bắt đầu với cùng một số mầm.
9. Không theo thứ tự cố định nào. Nếu thứ tự quan trọng, hãy sắp xếp các khoá trước.
10. Tỉ lệ trong mẫu thay đổi từ mẫu này sang mẫu khác. Tỉ lệ trong quần thể là một con số cố định, và ta dùng mẫu để ước lượng nó.
:::

## Bài tập

::: answer exr:f6-12-three-in-a-corner
Sau một bước có một khối hai nhân hai, và sau hai bước vẫn là khối ấy.
:::

::: solution exr:f6-12-three-in-a-corner
Ba ô đều chạm vào nhau, nên mỗi ô có hai hàng xóm sống và vẫn sống. Có một ô trống chạm vào cả ba, và nó thành ô sống. Mọi ô trống khác chạm vào nhiều nhất hai ô. Trong khối, mỗi ô có ba hàng xóm sống, và từ đó không có gì thay đổi.
:::

::: answer exr:f6-12-count-the-looks
Khoảng 10 800 lần nhìn, và khoảng một phần trăm giây.
:::

::: solution exr:f6-12-count-the-looks
Có $30 \times 40 = 1200$ ô, và mỗi ô cần nhiều nhất 9 lần nhìn: $1200 \times 9 = 10800$. Ở mép thì ít hơn. Con số chính xác là 10 384, và ước lượng cao hơn nó 4 phần trăm. Cho 100 bước, máy nhìn khoảng 1,1 triệu lần, và $1.1 \times 10^6 / 10^8 \approx 0.01$ giây.
:::

::: answer exr:f6-12-a-generation-by-hand
Thế hệ thứ hai là a, c, e, e, e, f, còn b và d mất đi. Thế hệ thứ ba là c, e, e, e, e, f. Xác suất là 4/6.
:::

::: solution exr:f6-12-a-generation-by-hand
Các số 4, 0, 4, 2, 5, 4 chỉ tới e, a, e, c, f, e. Sắp xếp lại: a ở chỗ 0, c ở chỗ 1, e ở các chỗ 2, 3 và 4, f ở chỗ 5. Các số 3, 2, 5, 3, 1, 4 giờ chỉ tới e, e, f, e, c, e. Chữ a mất đi. Bốn trong sáu bản sao là e, nên xác suất cho một chữ e mới là $4/6 \approx 0.67$.
:::

::: answer exr:f6-12-corner-and-edge
Hàng 0 và 1, cột 0 và 1. Ba hàng xóm ở góc, năm hàng xóm ở cạnh. Chương trình dừng với một cú panic, "index out of range" (chỉ số nằm ngoài khoảng cho phép).
:::

::: solution exr:f6-12-corner-and-edge
`max(-1, 0)` là 0 và `min(1, 5)` là 1, cho hàng cũng như cho cột. Như vậy là bốn ô, một trong số đó là chính ô ở góc, nên còn ba hàng xóm. Ở cạnh, trừ những ô nằm ngoài thì có $2 \times 3 = 6$ ô, và năm hàng xóm. Không có `max`, câu hỏi đầu tiên cho một ô ở hàng 0 là `g[-1]`, và không có hàng nào như thế.
:::

::: answer exr:f6-12-plus-sign
Cánh trái và cánh phải của dấu cộng là sai. Mẩu bị thiếu là `&& !itself`: ô vuông tự đếm mình là hàng xóm của chính nó.
:::

::: solution exr:f6-12-plus-sign
Sau bước 1, chỉ cột ba ô dựng đứng được phép sống. Hai đầu của hàng cũ là sai. Đầu bên trái có một hàng xóm sống, là ô giữa. Nếu nó đếm cả chính mình, nó được 2 và vẫn sống. Một ô trống tự đếm mình thì không thêm gì, nên các ô phía trên và phía dưới ô giữa là đúng.
:::

::: answer exr:f6-12-read-the-islands
1 707 hòn đảo sau 20 thế hệ và 138 sau 50 thế hệ. Tỉ lệ trung bình nằm từ 0,2524 đến 0,2526.
:::

::: solution exr:f6-12-read-the-islands
$10000 - 6591 - 1702 = 1707$ và $10000 - 7408 - 2454 = 138$. Sau 100 thế hệ, 2 524 hòn đảo có tỉ lệ 1 và 7 474 hòn đảo có tỉ lệ 0. Cộng lại, chúng cho $2524/10000 = 0.2524$. Hai hòn đảo chưa ngã ngũ thêm vào nhiều nhất $2/10000$. Chương trình đã in 0,2525.
:::

::: answer exr:f6-12-camouflage-claim
Nhiều nhất, chương trình cho thấy rằng một quy tắc cho từng vảy là đủ để tạo ra một hoa văn như thế. Trong đó không có con diều hâu nào.
:::

::: solution exr:f6-12-camouflage-claim
Một thế giới không thể nói gì về một vật không có trong nó. Chương trình ủng hộ câu "một quy tắc chỉ nhìn vào hàng xóm có thể tạo ra một mê cung". Với câu về diều hâu, phải có người quan sát xem diều hâu tìm thấy gì: chẳng hạn, đặt các mô hình có và không có hoa văn ngoài thực địa rồi đếm số lần bị tấn công.
:::

::: answer exr:f6-12-forty-snails
Một phần ba. Ốc nhảy sẽ ở gần con số ấy.
:::

::: solution exr:f6-12-forty-snails
Với 1/2, 40 con ốc ăn khoảng 20 ô trong một giờ và 10 ô mọc lại, nên màu xanh giảm. Với 1/3, chúng ăn 13,3 ô, và một phần hai mươi của 266,7 ô trống mọc lại, cũng là 13,3. Trong chương trình, bạn đổi số ốc trong `const`. Ốc nhảy sẽ cho kết quả cao hơn 1/3 một chút, vì giờ đây hai con gặp nhau trên một ô thường xuyên hơn. Ốc bò để lại nhiều hơn, vì chúng gặp vết của chính mình và của những con khác.
:::

::: answer exr:f6-12-no-young
Với $m = 12$, xác suất là 0,352, nên khoảng 4,2 chữ cái sẽ mất đi. Trong lần chạy là năm chữ.
:::

::: solution exr:f6-12-no-young
Một bản sao mới lấy một trong $m$ bản cũ, và $m - 1$ bản trong số đó không phải bản của ta. Vậy xác suất để nó bỏ qua bản của ta là $\frac{m-1}{m}$. Cả $m$ bản sao mới đều phải bỏ qua. Các lần rút không phụ thuộc vào nhau, nên các xác suất được nhân với nhau, $m$ lần cùng một thừa số. Với $m = 12$: $(11/12)^{12} \approx 0.352$. Số chữ cái mất đi trung bình là $12 \times 0.352 \approx 4.2$. Các chữ a, c, f, h và i đã mất, gần một chữ nhiều hơn số trung bình bạn chờ đợi, và điều đó không có gì lạ.
:::

::: answer exr:f6-12-which-colour-wins
$28/58 \approx 0.48$, so với dự đoán 0,5. Trong phòng thứ hai, khoảng một phần tư số chai sẽ có màu cam.
:::

::: solution exr:f6-12-which-colour-wins
Trong 58 chai đã ngã ngũ, 28 chai đi về màu cam, tức 0,48. Quy tắc nói $16/32 = 0.5$, tức là 29 trong 58. Với 8 trong 32 bản sao, xác suất cố định là $8/32 = 0.25$. Các số đếm 28 và 30 khớp tốt với một biến thể trung tính. Chúng không chứng minh điều đó, vì một lợi thế nhỏ khó mà lộ ra trong 58 chai. Tập E1, Chương 7, kể Buri còn thử những gì khác.
:::

::: answer exr:f6-12-how-long
Nó tăng khoảng 2 lần. Với 960 bản sao, hãy chờ đợi chừng 1 900 thế hệ.
:::

::: solution exr:f6-12-how-long
$21.4/9.7 = 2.2$, $45.1/21.4 = 2.1$, $92.3/45.1 = 2.0$. Vậy thời gian tăng gần như theo số bản sao. 960 bản sao gấp $960/48 = 20$ lần 48 bản, và $20 \times 92.3 \approx 1850$. Với 12 bản sao, lần chạy ngắn nhất mất 3 thế hệ và lần dài nhất mất 168, còn trung bình là 21,4. Một lần chạy có thể đã cho bất kì con số nào trong đó. Để viết chương trình, hãy đặt một vòng lặp qua 10 000 thế giới quanh chương trình với các chữ cái, đếm số vòng cho tới khi mọi bản sao giống nhau, và chia tổng cho 10 000. Chương trình đầy đủ là `c12sol3`.
:::

::: answer exr:f6-12-world-without-edges
5, 3 và 0. Tàu lượn về chỗ cũ sau 24 bước trên 6 nhân 6 ô và sau 40 bước trên 10 nhân 10 ô.
:::

::: solution exr:f6-12-world-without-edges
$(-1 + 6) \mathbin{\%} 6 = 5$, $(3 + 6) \mathbin{\%} 6 = 3$, $(6 + 6) \mathbin{\%} 6 = 0$. Vậy không chỉ số nào nằm ngoài, và ở mọi nơi vòng lặp có thể chạy từ `row - 1` đến `row + 1`. Câu hỏi cho một ô trở thành `g[(r+rows)%rows][(c+cols)%cols] && !itself`. Trong 4 bước, tàu lượn đi xuống một ô và sang phải một ô. Để vượt qua 6 ô, nó cần $4 \times 6 = 24$ bước, và với 10 ô là 40 bước. Chương trình `c12sol2` đếm được đúng như thế.
:::

::: answer exr:f6-12-lizard-skin
Lúc đầu khoảng 0,5. Nó giảm: 0,49, 0,46, 0,39 và 0,34 sau 0, 1, 10 và 100 bước trong lần chạy của chúng tôi với số mầm 1.
:::

::: hint exr:f6-12-lizard-skin
Hãy đọc tấm da cũ và viết một tấm da mới, như trong `next` của @sec:gliders-on-the-grid. Một ô ở góc có 3 hàng xóm, nên hãy chia cho con số bạn đã đếm chứ đừng chia cho 8. Một vảy ở giữa đám đông cùng màu với nó hay lật màu, còn một vảy ở giữa những vảy khác màu hầu như không bao giờ lật, nên tỉ lệ phải giảm. Một bước có thể trông như sau:

```go file=examples/F6/c12sol1/main.go region=change
// next gives the skin one step later, in a new grid.
func next(skin [][]bool, rng *rand.Rand) [][]bool {
    after := make([][]bool, size)
    for row := range after {
        after[row] = make([]bool, size)
        for col := range after[row] {
            chance := 0.01
            if sameShare(skin, row, col) > 0.5 {
                chance = 0.2
            }
            change := rng.Float64() < chance
            after[row][col] = skin[row][col] != change
        }
    }
    return after
}
```

Dấu `!=` giữa hai giá trị kiểu `bool` lật màu nếu `change` là `true`. Với câu hỏi cuối, hãy nghĩ về hình dạng và số hàng xóm của một vảy, về sự lớn lên, và về nơi hai xác suất kia sinh ra.
:::

::: answer exr:f6-12-generation-in-place
$20000/12 \approx 1667$ cho mỗi chỗ. Chương trình sai để chỗ cuối thắng thường xuyên gấp mười lần chỗ đầu.
:::

::: hint exr:f6-12-generation-in-place
Chỗ 0 bị ghi đè trước tiên. Từ lúc đó, chữ cũ của nó không còn nữa, trừ khi đã được rút, và mười một lần rút tiếp theo lấy từ một hàng đã thay đổi. Chữ cũ của chỗ 11 còn đó tới lần rút cuối, nên nó có thể được lấy mười hai lần. Trong cả hai chương trình, một lần chạy kết thúc với một chữ cái, và chữ nào cũng có thể thắng. Chỉ một phép đếm trên các chỗ mới cho thấy độ nghiêng. Hãy đổi chỗ các chữ lúc đầu, và hỏi kết quả có thay đổi theo không. Chương trình là `c12sol4`.
:::

::: answer exr:f6-12-two-copies
Một chữ cái mất đi trong 2 trên 4 cặp. $T = 2$ thế hệ, và $2(m - 1)$ cho cùng kết quả với $m = 2$.
:::

::: hint exr:f6-12-two-copies
Các cặp là aa, ab, ba và bb, mỗi cặp với xác suất 1/4. Dù thế nào thì một thế hệ cũng trôi qua. Sau đó, với xác suất 1/2 bạn đã xong, và với xác suất 1/2 bạn đứng ở nơi mình bắt đầu và trung bình cần thêm $T$ nữa. Để thử lời đoán, hãy tính $2(m - 1)$ với 6, 12, 24 và 48 và đặt cạnh 9,7, 21,4, 45,1 và 92,3. Lời đoán đúng tới vài phần trăm và lần nào cũng hơi lớn quá. Đó là một lời đoán được một chương trình kiểm tra, không phải một chứng minh.
:::
