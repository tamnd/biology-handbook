---
title: Lời giải
source: content/F6-programming-for-biologists/03-choices-and-loops/solutions.md
source_hash: "2ffcd1bc"
translator: agent:f6-ch03
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-03-ready
1. Nó tạo một ô tên là `massMilligrams` và đặt 420 vào đó.
2. `7 / 2` là 3, vì phép chia hai số nguyên bỏ đi phần dư. `7 % 2` là 1, chính là phần dư đó.
3. Từ dòng trên cùng xuống dòng dưới cùng, lần lượt từng dòng.
4. Cộng bốn khối lượng rồi chia cho 4.
5. Bạn biết rằng máy đã thực hiện được từng dòng. Bạn không biết các dòng ấy có nói đúng ý bạn hay không, nên bạn so kết quả với một giá trị đã biết.
:::

## Tự kiểm tra

::: answer chk:f6-03-at-the-limit
Hạt 400 mg vào "middle": 400 không hơn 400, nhưng nó hơn 300. Hạt 300 mg vào "small", vì 300 cũng không hơn 300.
:::

::: answer chk:f6-03-join-questions
`massMilligrams > 350 && holes == 0`. Cả hai phần phải đúng, nên chúng được nối bằng `&&`. Câu hỏi "có bằng 0 không?" dùng hai dấu bằng.
:::

::: answer chk:f6-03-inside-or-outside
Trong mỗi vòng, ô ấy sẽ được tạo mới với số 0 bên trong, và nó sẽ biến mất khi vòng kết thúc. Dòng cuối đứng bên ngoài vòng lặp và không nhìn thấy nó. Vì thế trình biên dịch từ chối chương trình với dòng chữ `undefined: heavy`: ở chỗ này không có ô nào mang tên đó.
:::

::: answer chk:f6-03-last-seed
Hạt cuối mang số 9999. $9999 \times 93 = 929907$. Bớt đi 929 789, còn dư 118. Khối lượng là $200 + 118 = 318$, tính bằng mg.
:::

::: answer chk:f6-03-index-or-letter
`dna[3]` là C, chữ cái thứ tư. Nhà sinh học nói "chữ số 3" là muốn nói chữ G đứng trước nó, tức `dna[2]` trong Go.
:::

::: answer chk:f6-03-only-g
Chỉ điều kiện thay đổi: `if dna[i] == 'G' {`. Số đếm là 2. Khi đó dòng cuối sẽ in "2 of 6 letters are G or C", và câu ấy sai. Vậy bạn phải sửa cả phần chữ.
:::

::: answer chk:f6-03-before-inside-after
Bạn cần một ô cho tổng và một ô cho số đếm, cả hai được tạo trước vòng lặp với số 0. Khối lượng được tính bên trong vòng lặp. Bên trong `if`, bạn cộng khối lượng vào tổng và cộng 1 vào số đếm. Sau vòng lặp, bạn lấy tổng chia cho số đếm, với `float64` bao quanh mỗi số. Nếu không có hạt nặng nào, số đếm sẽ là 0, nên hãy hỏi điều đó trước.
:::

::: answer chk:f6-03-which-for
(a) Số vòng đã biết: `for leaf := range 24`. (b) Không ai biết số vòng: dạng chỉ có điều kiện. (c) Mỗi chữ cái một vòng: `for _, letter := range dna`, hoặc dạng với `i` nếu bạn cần vị trí.
:::

::: answer chk:f6-03-does-it-end
Không. Sau các vòng, ô chứa 2, 4, 8, 16, 32, 64, 128, 256, 512 và 1024. Nó bước qua 1000 mà không trúng, nên `cells != 1000` vẫn đúng. Hãy viết `cells < 1000`, và vòng lặp kết thúc sau mười vòng.
:::

::: answer chk:f6-03-first-and-last
Chữ số 10 có chỉ số 9, và chữ số 20 có chỉ số 19. Số chữ cái là $20 - 10 + 1 = 11$.
:::

::: answer chk:f6-03-lambda-by-hand
$48502 / 3600 \approx 13.5$ giờ. Làm mỗi ngày tám giờ, bạn xong vào ngày thứ hai.
:::

## Nhớ lại

::: answer chk:f6-03-recall
1. `=` đặt một giá trị vào một ô đã có sẵn. `==` hỏi xem hai giá trị có bằng nhau không, và câu trả lời là `true` hoặc `false`.
2. Trường hợp ở trên. Máy hỏi từ trên xuống và dừng ở câu trả lời có đầu tiên.
3. 0, 1, 2 và 3.
4. `i := 0` một lần trước vòng đầu tiên, `i < len(dna)` trước mỗi vòng, `i++` sau mỗi vòng.
5. Trước vòng lặp. Bên trong vòng lặp, nó sẽ bị làm rỗng trong mỗi vòng.
6. `continue` bỏ qua phần còn lại của vòng này và đi tiếp với vòng kế. `break` kết thúc vòng lặp.
7. Chỉ số 19. Chương trình dừng với một cú panic, "index out of range".
8. Cả hai là số nguyên, nên Go bỏ đi phần sau dấu thập phân. Giá trị đúng 0,5 trở thành 0.
9. Trình biên dịch từ chối một văn bản sai ngữ pháp, và không có chương trình nào được tạo ra. Chương trình kia đã được tạo ra và đã chạy, và nó dừng ở một bước mà nó không thực hiện được.
10. Lấy một mẫu lớn hơn, chọn ngẫu nhiên.
:::

## Bài tập

::: answer exr:f6-03-water-the-pots
Chậu 0 và 1 chờ, chậu 2 và 3 được tưới một ít, và chậu 4 được tưới nhiều.
:::

::: solution exr:f6-03-water-the-pots
Đất khô ở mức 0, 20, 40, 60 và 80 phần trăm. Với chậu 3, `60 > 60` là sai, nên câu hỏi thứ hai được hỏi, và `60 >= 40` là đúng. Với `>= 60`, chỉ chậu 3 thay đổi, và nó được tưới nhiều.
:::

::: answer exr:f6-03-zero-percent
0 phần trăm là không thể khi đã tìm được 24 chữ cái bằng tay. Phép chia đầu tiên cho 0. Hãy dùng `100 * float64(gc) / float64(len(dna))`.
:::

::: solution exr:f6-03-zero-percent
Máy tính từ trái sang phải: trước hết là `gc/len(dna)`, tức `24/48`. Cả hai là số nguyên, nên kết quả là 0, và `0*100` vẫn là 0. Cách sửa là đổi cả hai số thành số dấu phẩy động trước khi chia.
:::

::: answer exr:f6-03-read-the-message
Dòng 8, kí tự 11. Người viết có ý `==`. Chương trình không chạy.
:::

::: solution exr:f6-03-read-the-message
Địa chỉ `main.go:8:11` nêu dòng 8 và kí tự số 11 trong dòng đó, chính là dấu `=`. Với một dấu `=`, người viết đã ra lệnh cho máy đặt 0 vào ô, và một mệnh lệnh thì không đúng cũng không sai. Thông báo đến từ trình biên dịch, nên không có chương trình nào được tạo ra và không có gì chạy. Cách sửa là `if holes == 0 {`.
:::

::: answer exr:f6-03-count-the-rounds
A chạy 6 vòng, B 6 vòng, C không vòng nào, và D 3 vòng. Chương trình in 15.
:::

::: solution exr:f6-03-count-the-rounds
Trong A, ô `i` chứa từ 0 đến 5, trong B nó chứa từ 1 đến 6: mỗi cái sáu vòng. Trong C, điều kiện `6 < 6` sai ngay trước vòng đầu tiên, nên không có vòng nào cả. Trong D, `i` chứa 0, 2 và 4. Giá trị kế tiếp là 6, và `6 < 6` là sai. Tổng là $6 + 6 + 0 + 3 = 15$.
:::

::: answer exr:f6-03-exactly-at-the-limit
Một chương trình có `>` và chương trình kia có `>=`. $5016 - 4983 = 33$ hạt nặng đúng 350 mg.
:::

::: solution exr:f6-03-exactly-at-the-limit
Sinh viên có 4 983 đã dùng `massMilligrams > 350`, và người kia dùng `massMilligrams >= 350`. Chỗ chênh 33 hạt khớp với ước lượng: một khối lượng trong 301 giá trị phải xuất hiện khoảng $10000 / 301 \approx 33$ lần. Một câu không còn chỗ ngờ là: "Chúng tôi đếm các hạt có khối lượng hơn 350 mg; các hạt nặng đúng 350 mg không được đếm."
:::

::: answer exr:f6-03-middle-size
101 khối lượng, nên khoảng 3 355 hạt. Chương trình đếm được 3 355. Với `||`, nó đếm cả 10 000 hạt.
:::

::: solution exr:f6-03-middle-size
Từ 300 đến 400, kể cả hai đầu, có $400 - 300 + 1 = 101$ khối lượng, và $10000 \times 101 / 301 \approx 3355$. Chỉ câu hỏi trong vòng lặp thay đổi, cùng với tên của ô: `if massMilligrams >= 300 && massMilligrams <= 400 {`. Với `||`, một câu trả lời có là đủ. Số nào cũng ít nhất là 300 hoặc nhiều nhất là 400, nên hạt nào cũng được đếm.
:::

::: answer exr:f6-03-to-a-billion
30 lần nhân đôi, mất 10 giờ.
:::

::: solution exr:f6-03-to-a-billion
Mười lần nhân đôi cho khoảng 1 000. Ba lượt mười lần nhân đôi cho khoảng $1000 \times 1000 \times 1000$, một tỉ. Không cần biết số vòng trước khi vào vòng lặp, nên dạng chỉ có điều kiện là hợp:

```go file=examples/F6/c03soldoubling/main.go region=loop
cells, doublings := 1, 0
for cells < 1000000000 {
    cells += cells
    doublings++
}
```

Sau vòng lặp, `doublings` chứa 30 và `cells` chứa 1073741824. $30 \times 20 = 600$ phút là 10 giờ. Trong một đĩa nuôi, thức ăn cạn đi và chất thải tích lại, nên các lần nhân đôi chậm dần rồi dừng.
:::

::: answer exr:f6-03-a-colleagues-loop
Nó tìm chiều dài của đoạn dài nhất gồm toàn một chữ cái. Bắt đầu ở 1 là đúng. Nó in 4.
:::

::: solution exr:f6-03-a-colleagues-loop
Tám chữ cái đầu là `GGGCGGCG`. Trước vòng lặp, cả hai ô chứa 1. Với `i` từ 1 đến 7, `here` lần lượt chứa 2, 3, 1, 1, 2, 1, 1, và `best` chứa 2, 3, 3, 3, 3, 3, 3. Vậy `here` là chiều dài của đoạn mà ngón tay đang đứng, và `best` là đoạn dài nhất cho tới lúc đó. Những cái tên hay hơn là `runLength` và `longestRun`. Vòng lặp so mỗi chữ cái với chữ đứng trước nó, `dna[i-1]`. Với chỉ số 0 thì không có chữ nào ở trước, nên chuyến đi phải bắt đầu ở 1. Trong 48 chữ cái, đoạn đầu tiên dài 4 là TTTT.
:::

::: answer exr:f6-03-lightest-bean
Hạt nào cũng nặng ít nhất 200 mg. Ô bắt đầu từ 0, và không hạt nào nhẹ hơn 0. Hãy bắt đầu với một số lớn hơn mọi hạt, ví dụ 501. Khi đó câu trả lời là 200 mg.
:::

::: solution exr:f6-03-lightest-bean
Trong ba vòng đầu, máy hỏi `200 < 0`, `293 < 0` và `386 < 0`. Tất cả đều sai, và nó cứ thế đi tới cuối. Giá trị ban đầu 0 là đúng cho một tổng, và sai cho một giá trị nhỏ nhất. Với `smallestMilligrams := 501`, hạt đầu tiên đi vào ô, và về sau hạt nào nhẹ hơn sẽ thay thế nó.
:::

::: answer exr:f6-03-beans-in-a-bed
8 khoảng cách và 9 hạt. Với `<` nó đếm được 8, và hạt ở 200 cm bị thiếu.
:::

::: solution exr:f6-03-beans-in-a-bed
$200 / 25 = 8$ khoảng cách, và số hạt nhiều hơn số khoảng cách một hạt, nên là 9. Vòng lặp bắt đầu bằng `for place := 0; place <= 200; place += 25 {`, và bên trong nó là `beans++`. Với `<`, câu hỏi cuối, `200 < 200`, là sai, và hạt ở đầu xa không được đếm.
:::

::: answer exr:f6-03-boxes-of-a-tray
Cuối cùng `pickedUp` chứa 6 và `sown` chứa 3. Hạt 6 không bao giờ được nhặt lên.
:::

::: solution exr:f6-03-boxes-of-a-tray
| seed | khối lượng, mg | pickedUp | sown | continue hay break? |
| --- | --- | --- | --- | --- |
| 0 | 200 | 1 | 0 | |
| 1 | 293 | 2 | 0 | |
| 2 | 386 | 3 | 1 | |
| 3 | 479 | 4 | 2 | |
| 4 | 271 | 5 | 2 | continue |
| 5 | 364 | 6 | 3 | break |

Sau hạt 5 thì khay đầy, nên vòng lặp kết thúc và hạt 6 ở lại trong ngăn kéo.
:::

::: answer exr:f6-03-mendel-by-a-rule
5 493 hạt trơn và 1 831 hạt nhăn. Mỗi con số cách con số của Mendel 19 đơn vị. Nó không cho thấy gì về di truyền, vì quy tắc là do tay người đặt vào.
:::

::: solution exr:f6-03-mendel-by-a-rule
Một hạt là hạt nhăn khi `seed%4 == 3`, nên vòng lặp hỏi điều này, với `wrinkled++` sau `if` và `round++` sau `else`. Chương trình in `5493 round, 1831 wrinkled`. Tính bằng tay, $7324 / 4 = 1831$. Người bạn kia đi vòng tròn: ta đã viết "cứ bốn hạt có một hạt nhăn" vào chương trình, nên điều đó lại đi ra. Phép so sánh chỉ nói rằng các con số của Mendel nằm gần tỉ lệ ba trên một. Muốn biết vì sao thì phải lai các cây với nhau.
:::

::: answer exr:f6-03-same-for-all
Phần xử lí như nhau là đúng. Từ đó không suy ra được "không có sai sót". Hãy đòi xem chương trình và kết quả của nó trên một trường hợp nhỏ đã được phân loại bằng tay.
:::

::: solution exr:f6-03-same-for-all
Chương trình đúng là hỏi mỗi hạt cùng một câu hỏi mà không mệt. Nhưng một câu hỏi sai thì cũng được hỏi cho mọi hạt. Hai lỗi im lặng: các trường hợp của một `switch` xếp sai thứ tự, và một chuyến đi bắt đầu ở 1 nên bỏ sót hạt đầu tiên. Các tác giả nên nói quy tắc là gì, kể cả với một hạt ở đúng giới hạn, và đưa chương trình cho người đọc.
:::

::: answer exr:f6-03-find-a-word
Với 48 chữ cái, `i` lớn nhất là 45. ATG bắt đầu ở chữ số 31, và chỉ ở đó. Chỗ tìm thấy này không chứng tỏ một gene bắt đầu ở đó.
:::

::: hint exr:f6-03-find-a-word
Chữ cái thứ ba có chỉ số `i+2`, và chỉ số cuối cùng là `len(dna)-1`. Vậy `i+2` phải nhỏ hơn `len(dna)`. Hãy nối ba câu hỏi bằng `&&`. Hai văn bản ngắn có từ cần tìm ở chỗ đầu tiên và ở chỗ cuối cùng có thể. Với câu hỏi cuối, hãy nghĩ xem ba chữ cái cho trước tình cờ xuất hiện thường đến mức nào trong một văn bản dài.
:::

::: answer exr:f6-03-map-of-the-tray
Dòng ở trong cùng chạy 96 lần. Số thứ tự của hạt là `12*row + column`. Khoảng 48 hạt phải là hạt nặng, và chương trình đếm được 46. Bản đồ có những đường chéo, nên trông nó không giống ngẫu nhiên.
:::

::: hint exr:f6-03-map-of-the-tray
Trong mỗi vòng của vòng lặp ngoài, vòng lặp trong chạy hết các vòng của nó. Trước hạt đầu tiên của hàng 1 có 12 hạt, trước hàng 2 có 24 hạt. `fmt.Printf("#")` in mà không kết thúc dòng, và `fmt.Println()` kết thúc dòng. Hãy so với kết quả này:

```text file=examples/F6/c03soltray/session.txt region=run
$ go run .
..##.##..#..
#..##.##..#.
.#..##.##.##
..#..##.##.#
#..#..##.##.
##..#..#..##
.##..#..#..#
#.##..#..#..
46 heavy beans in the tray
```

Rồi đưa ngón tay theo những đường chéo của bản đồ. Hạt đậu từ một ngăn kéo thật có tạo ra những đường như thế không?
:::
