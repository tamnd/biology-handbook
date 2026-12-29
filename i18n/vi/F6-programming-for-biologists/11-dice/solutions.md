---
title: Lời giải
source: content/F6-programming-for-biologists/11-dice/solutions.md
source_hash: "68212863"
translator: agent:f6-ch11
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-11-ready
1. Bằng 6, số dư của phép chia: $38 - 2 \times 16 = 6$.
2. Giá trị cuối cùng có chỉ số 9. `masses[:4]` chứa bốn giá trị đầu, với các chỉ số từ 0 đến 3.
3. Thông báo được in ra và bài kiểm thử tính là hỏng. Phần còn lại của hàm kiểm thử vẫn chạy.
4. Nó nói về phương pháp. Trong 100 khoảng được làm theo cách này từ 100 mẫu, khoảng 95 chứa số trung bình thật.
:::

## Tự kiểm tra

::: answer chk:f6-11-even-odd
Các số lẻ và chẵn thay phiên nhau đều đặn: 7, 6, 1, 8, 11, 10 và cứ thế. Đồng xu này ra sấp, ngửa, sấp, ngửa. Đúng tỉ lệ ngửa thì chưa đủ. Thứ tự cũng phải trông như ngẫu nhiên.
:::

::: answer chk:f6-11-one-throw-more
Các quả của cô ấy khác đi. Con xúc xắc đã dùng mất bước đầu tiên của cuộc đi, nên mọi hạt đậu của cô ấy dời lên một chỗ. Số mầm chỉ cố định kết quả khi đi cùng với chương trình.
:::

::: answer chk:f6-11-red-test
Có thể mỗi lần chạy có số mầm mới, chẳng hạn lấy từ đồng hồ. Và có thể các giới hạn quá hẹp. Người bạn nên cố định số mầm và dùng giới hạn bốn độ lệch chuẩn. Một bài kiểm thử được chạy lại cho đến khi đạt thì không kiểm thử điều gì.
:::

::: answer chk:f6-11-which-way
(a) Không trả lại: một cây không thể đứng bên cửa sổ hai lần. (b) Có trả lại: xúc xắc có thể ra lại cùng một mặt. (c) Không trả lại: xáo chín con ếch, ba con đầu ăn thức ăn mới và ba con tiếp theo ăn thức ăn cũ.
:::

::: answer chk:f6-11-what-spreads
Khoảng ấy nói về số trung bình của cả đàn chứ không nói về từng con chim. Các số trung bình của mười con nằm gần nhau hơn nhiều so với từng con, vì con nhẹ và con nặng bù cho nhau.
:::

::: answer chk:f6-11-million-rounds
Hai đầu của khoảng giờ hầu như không đổi từ số mầm này sang số mầm khác. Khoảng không hẹp đi, và nó không chứa số trung bình thật thường xuyên hơn. Trong đó vẫn chỉ có năm con chim.
:::

::: answer chk:f6-11-funnel
Khoảng 1,5 điểm phần trăm. Số hạt nhiều gấp một trăm làm tỉ lệ vững gấp mười.
:::

## Nhớ lại

::: answer chk:f6-11-recall
1. `copy` đặt các giá trị vào một *slice* thứ hai. Sau `again := xs`, cả hai tên chỉ cùng những giá trị ấy, và thay đổi ở bên này hiện ra ở bên kia.
2. Nếu không, bạn dễ coi bất cứ thứ gì chương trình in ra là đáp số đúng.
3. Bỏ con chim ấy khỏi số trung bình, đếm nó, và nói rõ điều đó. Một ô trống không phải là khối lượng 0.
4. Nó còn một nửa, vì căn bậc hai của 4 là 2.
5. Mẫu ngẫu nhiên chọn những cá thể mà bạn nghiên cứu, và cho phép bạn nói về quần thể. Phân bổ ngẫu nhiên chia các nghiệm thức cho chúng, và làm cho phép so sánh công bằng.
:::

## Bài tập

::: answer exr:f6-11-another-ring
1\. 13, 4, 7, 6. 2\. Sau 1 là 7 rồi 15, và từ đó mãi mãi là 15.
:::

::: solution exr:f6-11-another-ring
$5 \times 2 + 3 = 13$. $5 \times 13 + 3 = 68$, và $68 - 64 = 4$. $5 \times 4 + 3 = 23$, và $23 - 16 = 7$. Sau 7 là 6, như trước. Đó vẫn là cái vòng cũ, bước vào ở một chỗ khác.

Với 4 thay cho 5: $4 \times 1 + 3 = 7$, rồi $31 - 16 = 15$, rồi $63 - 48 = 15$. Cuộc đi đứng yên. Một thay đổi nhỏ trong quy tắc làm ra một bộ sinh vô dụng, nên hãy dùng bộ sinh mà nhiều người đã thử.
:::

::: answer exr:f6-11-mean-of-the-die
1\. 3,5. 2\. Thiếu `+ 1`.
:::

::: solution exr:f6-11-mean-of-the-die
Trung bình của 1 đến 6 là $21 / 6 = 3.5$. Trung bình của 0 đến 5 là $15 / 6 = 2.5$. Vậy dòng ấy có `dice.IntN(6)` ở chỗ đáng ra là `dice.IntN(6) + 1`. Chương trình chạy mà không báo gì, và chỉ có phép so với số bạn tự tính mới cho thấy lỗi.
:::

::: answer exr:f6-11-two-equal-groups
Cả hai bộ sinh bắt đầu với cùng số mầm, nên hai nhóm có cùng mười chiều cao. Hãy tạo một bộ sinh và rút cả hai nhóm từ nó, nhóm này sau nhóm kia.
:::

::: solution exr:f6-11-two-equal-groups
Hai nhóm là một nhóm được viết ra hai lần, và hiệu của chúng bằng 0 với mọi số mầm. Với một bộ sinh, nhóm thứ hai đi tiếp từ chỗ nhóm thứ nhất dừng lại. Một hiệu lần nào cũng đúng bằng 0 là một lời cảnh báo, như những số trung bình không chịu xê dịch ở @sec:samples-from-a-list.
:::

::: answer exr:f6-11-mix-the-pots
1\. Với số mầm 42, các chậu 2, 3, 7 và 1 được ánh sáng. 2\. Khi ấy bạn chọn các nhóm, chứ không phải ngẫu nhiên.
:::

::: solution exr:f6-11-mix-the-pots
Tạo một *slice* với các số từ 1 đến 8, xáo nó, rồi in `pots[:4]` và `pots[4:]`:

```text file=examples/F6/c11sol1/session.txt region=run
$ go run .
light: [2 3 7 1]
dark:  [6 8 5 4]
seed 42
```

Nếu bạn thử các số mầm cho đến khi các nhóm vừa ý, thì chính ý của bạn về "đẹp mắt" quyết định cây nào đi đâu. [[random-assignment|Phân bổ ngẫu nhiên]] sinh ra để ngăn điều đó. Nếu chiều cao quan trọng, hãy ghép các cây cao bằng nhau thành cặp và để xúc xắc quyết định trong từng cặp.
:::

::: answer exr:f6-11-small-test
Lỗi lọt qua gần như luôn luôn với 80 hạt, khoảng một trong mười hai lần chạy với 800 hạt, và không lần nào với 8 000 hạt.
:::

::: solution exr:f6-11-small-test
Độ lệch chuẩn là $\sqrt{n \times \frac{3}{16}}$. Với 80 hạt nó là 3,87, nên bài kiểm thử cho phép từ 5 đến 35. Với 800 hạt nó là 12,2, và bài kiểm thử cho phép từ 152 đến 248. Với 8 000 hạt, nó cho phép từ 1 845 đến 2 155.

```text file=examples/F6/c11sol5/session.txt region=run
$ go run .
peas   faulty function passes, seed 11
  80    984 of 1000
 800     82 of 1000
8000      0 of 1000
```

Với 80 hạt, chương trình sai cho khoảng 27, và số ấy nằm bên trong. Bài kiểm thử báo đạt mà không có giá trị gì. Với 800 hạt, số đếm sai là khoảng 267, gần giới hạn, và đôi khi ngẫu nhiên đưa nó vào trong.
:::

::: answer exr:f6-11-weldons-patience
Khoảng 184 000 con, tức 15 300 lần gieo mười hai con. Như thế mất hơn 42 giờ.
:::

::: solution exr:f6-11-weldons-patience
Chênh lệch là 0,0044. Một con xúc xắc có độ lệch chuẩn $\sqrt{\frac{1}{3} \times \frac{2}{3}} = 0.471$, và tỉ lệ trong $n$ con có $0.471 / \sqrt{n}$. Bốn lần như thế phải bằng 0,0044. Vậy $\sqrt{n} = 4 \times 0.471 / 0.0044 = 428$ và $n$ bằng khoảng 184 000. Chia cho 12 được 15 300 lần gieo, mất 153 000 giây. Với 120 con, bạn chỉ tìm ra được một con xúc xắc lệch rất nhiều.
:::

::: answer exr:f6-11-median-interval
Từ 4 525 g đến 5 425 g, quanh trung vị 4 975 g. Khoảng này rộng 900 g, còn khoảng của số trung bình rộng 635 g.
:::

::: solution exr:f6-11-median-interval
Viết một hàm `median`, xếp thứ tự một bản sao của các giá trị rồi lấy giá trị ở giữa, hoặc trung bình của hai giá trị ở giữa. Khi đó chỉ một dòng của vòng lặp thay đổi, `median` thay cho `mean`.

Trung vị của mười con chim này bằng đúng số trung bình của chúng chỉ là tình cờ. Trung vị của một mẫu rút lại luôn là một trong mười khối lượng, hoặc điểm giữa của hai khối lượng, nên chỉ có ít giá trị có thể có.
:::

::: answer exr:f6-11-all-27
Trung bình là 3 và phương sai là 1,5556, tức là $\frac{14}{9}$. 1\. Không. 2\. $10^{10}$, quá nhiều để viết ra.
:::

::: solution exr:f6-11-all-27
Mỗi vòng lặp chạy qua ba chiếc lá, và dòng trong cùng tính `(a+b+c)/3`.

Ở đây không có gì để cho ngẫu nhiên, nên không có số mầm. @prop:f6-11-bootstrap-variance nói cùng điều ấy. Với mười con chim, có mười lựa chọn trong mỗi lần của mười lần rút. Xúc xắc lấy 10 000 trong số các mẫu rút lại này làm một mẫu, và như thế đủ để thấy độ phân tán.
:::

::: answer exr:f6-11-sprouted-seeds
1\. Từ 0,70 đến 1,00 với 17 trên 20, và từ 1,00 đến 1,00 với 20 trên 20. 2\. Nó nói rằng hạt nào cũng sẽ nảy mầm, mà 20 hạt thì không chứng minh được điều đó.
:::

::: solution exr:f6-11-sprouted-seeds
```text file=examples/F6/c11sol4/session.txt region=run
$ go run .
17 of 20: from 0.70 to 1.00, seed 11
20 of 20: from 1.00 to 1.00, seed 11
```

Trên khay thứ hai, mọi giá trị là 1, nên mẫu rút lại nào cũng có số trung bình 1. Nhưng nếu loại hạt này chỉ nảy mầm 9 trên 10, một khay 20 hạt vẫn nảy hết với xác suất $0.9^{20} = 0.12$. Mẫu không có hình ảnh nào về những hạt không nảy, và *bootstrap* không tự nghĩ ra được.
:::

::: answer exr:f6-11-read-the-cover
1\. Với 3 con chim, trong 27 trên 100 mẫu. 2\. Khoảng 0,49 điểm phần trăm. 3\. Có thể là ngẫu nhiên.
:::

::: solution exr:f6-11-read-the-cover
Với 3 con chim, $2000 - 1465 = 535$ khoảng trượt khỏi số trung bình thật. Đó là 27 trên 100, trong khi lời hứa là 5 trên 100.

Độ lệch chuẩn của tỉ lệ là $\sqrt{0.95 \times 0.05 / 2000} = 0.0049$. Với 50 con chim, 1 882 trong 2 000 khoảng chứa số trung bình, tức là 94,1 phần trăm. Như vậy là thấp hơn 95 một đoạn 0,9, hay 1,8 độ lệch chuẩn. Thỉnh thoảng ngẫu nhiên làm được điều đó. Nhiều mẫu hơn sẽ cho biết: với 20 000 mẫu, độ lệch chuẩn là 0,15 điểm phần trăm.
:::

::: answer exr:f6-11-three-whales
Ba giá trị là quá ít cho khoảng này, nhiều vòng hơn không làm nó chính xác hơn, và chiều dài lớn nhất của một loài không thể đến từ một phép *bootstrap*.
:::

::: solution exr:f6-11-three-whales
Với ba con vật, khoảng này trượt khỏi số trung bình thật nhiều hơn hẳn mức nó hứa. Một triệu vòng làm hai đầu vững lại mà không kể thêm gì về cá voi. Chiều dài lớn nhất trong một mẫu rút lại bất kì là chiều dài lớn nhất trong ba con. Số liệu ủng hộ câu này: "Con dài nhất trong ba con cá voi mà chúng tôi đo dài 13,0 m, và ba con là quá ít để đưa ra một số trung bình cho quần thể."
:::

::: answer exr:f6-11-with-plant-food
Các cây có bón trung bình cao hơn 10,9 mm, với khoảng từ 2,1 đến 19,5 mm. Hãy rút tám giá trị từ mỗi nhóm, nhóm nào riêng nhóm ấy. Với tám cây trong một nhóm, khoảng này hứa hơi quá.
:::

::: hint exr:f6-11-with-plant-food
Trong mỗi vòng, hãy rút hai mẫu rút lại, một từ các cây có bón và một từ các cây không bón, rồi giữ hiệu của hai số trung bình. Đừng bao giờ trộn hai nhóm: đó là trò chơi của [[permutation-test|phép thử hoán vị]].

```text file=examples/F6/c11sol6/session.txt region=run
$ go run .
difference 10.9 mm, from 2.1 to 19.5 mm, seed 11
```
:::

::: answer exr:f6-11-chicks-in-nests
Với từng chim non: từ 391,7 đến 412,1 g. Với các tổ nguyên vẹn: từ 383,3 đến 423,2 g, rộng khoảng gấp đôi. Khoảng thứ hai nói thật. Chim non cùng tổ giống nhau, nên có năm giá trị độc lập chứ không phải hai mươi. Dù vậy, năm tổ vẫn là ít.
:::

::: hint exr:f6-11-chicks-in-nests
Cho mỗi tổ một *struct* có một *slice* các khối lượng, như ở Chương 5. Rút chỉ số của một tổ năm lần, có trả lại, và thêm mọi chim non của tổ ấy vào mẫu rút lại.

```text file=examples/F6/c11sol7/session.txt region=run
$ go run .
seed 11
chicks drawn: 391.7 to 412.1 g
nests drawn:  383.3 to 423.2 g
```
:::

::: answer exr:f6-11-orders-and-seeds
Có $25! = 1.55 \times 10^{25}$ thứ tự và $2^{64} = 1.84 \times 10^{19}$ số mầm. Vậy nhiều nhất chỉ một trong khoảng 840 000 thứ tự có thể ra. Với thí nghiệm, điều đó không quan trọng.
:::

::: hint exr:f6-11-orders-and-seeds
Chỗ thứ nhất có 25 chậu để chọn, chỗ thứ hai có 24, và cứ thế. Mỗi số mầm cho một thứ tự. Một thí nghiệm công bằng cần mỗi chậu có cùng cơ hội được ánh sáng, và không ai được chọn. Hãy hỏi xem một thứ tự bị thiếu có thể thiên vị một chậu nào không.
:::

::: answer exr:f6-11-middle-square
1\. 44, 93, 64, 9, 8, 6, 3, 0. 2\. 24 cho 57, và 57 lại cho 24. 3\. 62 trong 100 điểm bắt đầu kết thúc ở 0.
:::

::: hint exr:f6-11-middle-square
`number * number / 10 % 100` cắt bỏ chữ số cuối và giữ hai chữ số tiếp theo. Một trăm bước là đủ cho mỗi điểm bắt đầu, vì chỉ có 100 số.

```text file=examples/F6/c11sol8/session.txt region=run
$ go run .
44 93 64 9 8 6 3 0
62 of 100 starts end at 0
```
:::
