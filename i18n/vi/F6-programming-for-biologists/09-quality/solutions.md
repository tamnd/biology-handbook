---
title: Lời giải
source: content/F6-programming-for-biologists/09-quality/solutions.md
source_hash: "ba2c5986"
translator: agent:f6-ch09
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-09-ready
1. `dna[0]` là chữ cái đầu tiên, `G`, và `len(dna)` là 7.
2. Nó lấy dòng kế tiếp của tệp và trả lời `true`. Ở cuối tệp, nó trả lời `false`.
3. `GATT`, với các chỉ số từ 0 đến 3.
4. `GTAATC`. Các đối tác của `GATTAC` là `CTAATG`, và đọc ngược lại thì được `GTAATC`.
5. Hai. Mỗi lần rút mang lại trung bình 0,01 hạt đỏ, và 200 lần rút mang lại 2.
:::

## Tự kiểm tra

::: answer chk:f6-09-copies
Một phân tử sẽ sáng quá mờ. Nhưng các bản sao có thể lệch nhịp, và khi đó một đốm cho thấy một hỗn hợp màu.
:::

::: answer chk:f6-09-unequal
Không ai biết kí hiệu bị thiếu ở chỗ nào. Nếu đó là kí hiệu đầu tiên, mỗi chữ cái mang mức ngờ của chữ bên cạnh, và một lần đoán sẽ che mất điều này.
:::

::: answer chk:f6-09-decode
30, 40 và 20. Các xác suất là 1/1 000, 1/10 000 và 1/100.
:::

::: answer chk:f6-09-two-reads
Cả hai có trung bình 25. Đoạn C có $3 \times 0.001 + 0.1 = 0.103$ chữ cái sai kì vọng. Đoạn D có $4 \times 10^{-2.5} = 4 \times 0.00316 = 0.013$. Đoạn D tốt hơn tám lần.
:::

::: answer chk:f6-09-index
Nó đòi một ô có chỉ số 154, mà ô này không tồn tại. Chương trình dừng với một cú *panic* (Chương 3, Rẽ nhánh và vòng lặp).
:::

::: answer chk:f6-09-order
Đoạn Q có tổng 2,3 trước khi cắt. Nếu bạn xét trước, nó bị để riêng, và 60 chữ cái tốt của nó mất đi.
:::

::: answer chk:f6-09-one-read-differs
Nhiều khả năng đó là lỗi của việc đọc. Kí hiệu `+` là điểm 10, tức là một chữ sai trong mười chữ, và 29 nhân chứng nói ngược lại nó.
:::

## Nhớ lại

::: answer chk:f6-09-recall
1. Tên sau dấu `@`, các chữ cái, một dòng bắt đầu bằng `+`, và các kí hiệu của điểm.
2. Xác suất là 1/1 000.
3. Vì điểm là một logarit. Trung bình của nó che mất một chữ cái kém, chữ mang lại phần lớn số lỗi.
4. Các bản sao lệch nhịp, và máy đọc quá đầu của những đoạn ngắn.
5. Các chữ cái sau adapter không phải của virus.
6. Mọi đoạn đọc của chỗ ấy đều cho thấy nó, với điểm tốt và từ cả hai mạch.
7. *Slice* giữ các giá trị thành một hàng và được hỏi bằng chỉ số. *Map* giữ mỗi giá trị dưới một cái nhãn do bạn chọn và được hỏi bằng cái nhãn ấy.
8. Ngẫu nhiên chọn những hạt đậu nào vào mỗi mẫu.
:::

## Bài tập

::: answer exr:f6-09-four-signs
0,1111 chữ cái sai. Chữ cái thứ ba mang lại chín phần mười của số đó.
:::

::: solution exr:f6-09-four-signs
Các mã 73, 53, 43 và 63 cho các điểm 40, 20, 10 và 30, với các xác suất 0,0001, 0,01, 0,1 và 0,001. Tổng là 0,1111. Chữ cái có kí hiệu `+` mang lại 0,1 trong đó, tức là 90 phần trăm.
:::

::: answer exr:f6-09-three-poor-letters
Các chữ cái 1, 5 và 8, với các điểm 18, 12 và 14, rồi tới `3 poor letters`.
:::

::: solution exr:f6-09-three-poor-letters
Bớt 33 khỏi mỗi mã. Tám kí hiệu `3>AB-FF/` có các điểm 18, 29, 32, 33, 12, 37, 37 và 14. Ba điểm dưới 20. Chương trình đếm các chỗ từ 1, vì nó in `i+1`:

```text file=examples/F6/c09poor/session.txt region=run
$ go run .
letter 1 has the score 18
letter 5 has the score 12
letter 8 has the score 14
3 poor letters
```
:::

::: answer exr:f6-09-broken-read
Đoạn đọc 2. Dòng dấu cộng và các kí hiệu của nó bị thiếu. Phép chia chỉ báo cho bạn nếu bạn nhìn vào số dư.
:::

::: solution exr:f6-09-broken-read
1. Cái tên trong thông báo là `@SRR22857920.2`, đoạn đọc thứ hai.
2. Các dòng 1 đến 4 thuộc đoạn đọc 1. Dòng 5 và 6 là tên và các chữ cái của đoạn đọc 2. Dòng 7 và 8, dấu cộng và các kí hiệu, bị thiếu.
3. $6 / 4$ là một rưỡi. Trong Go, phép chia hai số nguyên cho 1. Một chương trình phải hỏi xem `lines % 4` có bằng 0 không.
:::

::: answer exr:f6-09-twice-as-good
0,1 và 10 chữ cái sai. Các đoạn đọc mới tốt hơn một trăm lần.
:::

::: solution exr:f6-09-twice-as-good
Điểm 40 là xác suất 0,0001, và 1 000 chữ cái mang lại 0,1 chữ sai. Điểm 20 là xác suất 0,01, và chúng mang lại 10. Một câu tốt hơn: "Một chữ cái của tôi sai ít hơn một trăm lần so với một chữ cái của bạn."
:::

::: answer exr:f6-09-forgot-to-subtract
Hàm lấy mã làm điểm và không bớt 33.
:::

::: solution exr:f6-09-forgot-to-subtract
1. Dòng trong vòng lặp phải xuất phát từ `float64(code) - 33`.
2. Mã của `+` là 43. Hàm dùng $10^{-4.3} \approx 0.00005$. Xác suất đúng là $10^{-1} = 0.1$, lớn hơn hai nghìn lần.
3. Với `III+`, tổng tính bằng tay là 0,1003, và hàm cho một số nhỏ hơn nhiều.
:::

::: answer exr:f6-09-longest-read
Hơn 21,9 và hơn 31,9. Số chữ cái gấp mười thì cần thêm mười điểm.
:::

::: solution exr:f6-09-longest-read
Số kì vọng là $L \times 10^{-Q/10}$. Quy tắc đòi số này nhỏ hơn 1, nên $L < 10^{Q/10}$. Lấy logarit cơ số mười của cả hai vế: $\log_{10} L < Q/10$, tức là $Q > 10 \log_{10} L$. Với $L = 154$, logarit là 2,19, và giới hạn là 21,9. Với $L = 1540$, nó là 3,19, và giới hạn là 31,9. Một đoạn đọc dài gấp mười phải có ít lỗi hơn mười lần ở mỗi chữ cái.
:::

::: answer exr:f6-09-letters-that-stay
Các đoạn đọc nguyên, 118 272 so với 103 232. Nhưng nhiều chữ cái trong đó không phải của virus.
:::

::: solution exr:f6-09-letters-that-stay
Trong vòng lặp, cộng `len(r.letters)` vào chỗ số 1. Chương trình nằm trong `c09sol1`:

```text file=examples/F6/c09sol1/session.txt region=run
$ go run . lambda-reads.fastq
118272 letters in whole reads
103232 letters when the adapter is cut first
```

$768 \times 154 = 118272$, nên con số đầu là đúng. Ai đếm chữ cái sẽ chọn cách thứ nhất, và sẽ mang hàng nghìn chữ cái của adapter và nhiễu vào virus.
:::

::: answer exr:f6-09-somebody-elses-function
Nó cắt các chữ cái ở cuối chừng nào điểm của chúng còn dưới 20. Hai lần gọi cho `GATTAC` và `GATT`.
:::

::: solution exr:f6-09-somebody-elses-function
`n` bắt đầu ở 7, là độ dài. `scores[6]` là `/`, có mã nhỏ hơn mã của `5`, nên `n` thành 6. `scores[5]` là `I`, không nhỏ hơn, nên vòng lặp kết thúc. Kí hiệu kém `+` ở vị trí thứ ba vẫn còn. Ở lần gọi thứ hai, `/`, `-` và `+` rơi ra, và còn lại bốn chữ cái:

```text file=examples/F6/c09tail/session.txt region=run
$ go run .
GATTAC
GATT
```

Kí hiệu `5` có mã 53, tức là điểm 20. Một cái tên tốt là `trimPoorEnd`, với câu đầu tiên của đáp án làm chú thích.
:::

::: answer exr:f6-09-few-carry-most
9,3 phần trăm số chữ cái mang 93 phần trăm số chữ sai.
:::

::: solution exr:f6-09-few-carry-most
Lấy vòng lặp của `c09sum`, và thêm một câu hỏi về điểm, `if score < 20`. Chương trình nằm trong `c09sol2`:

```text file=examples/F6/c09sol2/session.txt region=run
$ go run . lambda-reads.fastq
14386 letters have a score below 20
they carry 492.7 of 530.8 wrong letters
```

$14386 / 154000 = 0.093$, và $492.7 / 530.8 = 0.93$. Cắt các chữ cái kém là một kế hoạch tốt khi chúng đứng cạnh nhau ở một đầu. Khi chúng nằm rải rác, bạn biết nên ngờ những chữ nào.
:::

::: answer exr:f6-09-a-human-genome
Khoảng 93 triệu chữ cái sai, và khoảng 0,03 trên mỗi chỗ.
:::

::: solution exr:f6-09-a-human-genome
$3.1 \times 10^9 \times 30 = 9.3 \times 10^{10}$ chữ cái được đọc. Một trong 1 000 chữ bị sai, tức là $9.3 \times 10^7$. Trên một chỗ có 30 chữ cái, nên có $30 \times 0.001 = 0.03$ chữ sai. Ở phần lớn các chỗ, cả 30 chữ nhất trí. Ở khoảng ba trong một trăm chỗ, có một chữ khác, đối lại 29 chữ kia.
:::

::: answer exr:f6-09-twelve-letters-by-chance
1 trong 16,8 triệu. Trong 1 000 đoạn đọc, bạn chờ đợi 0,009 lần khớp ngẫu nhiên. Ba chữ cái thì xuất hiện khoảng 2,4 lần trong mỗi đoạn đọc.
:::

::: solution exr:f6-09-twelve-letters-by-chance
$4^{12} = 16777216$, nên xác suất ở một chỗ là 1 trong 16,8 triệu. Có $1000 \times 143 = 143000$ chỗ, và $143000 / 16777216 = 0.0085$. Với ba chữ cái, $4^3 = 64$, và một đoạn đọc có 152 chỗ bắt đầu, nên có $152 / 64 = 2.4$ lần khớp. Chương trình sẽ cắt phần lớn các đoạn đọc ở một chữ `CTG` của virus và vứt đi DNA tốt. Cái giá của mười hai chữ cái là một adapter bắt đầu trong mười một vị trí cuối của đoạn đọc sẽ không được tìm thấy.
:::

::: answer exr:f6-09-judge-the-average
Bước đi từ điểm trung bình tới xác suất. Phần ấy là 13,8 phần trăm.
:::

::: solution exr:f6-09-judge-the-average
Điểm trung bình 30 không có nghĩa là xác suất trung bình 0,001, như đoạn đọc 171 cho thấy: 1,77 chứ không phải 0,15. Phần ấy là $123 / 891 = 0.138$. Một câu tốt hơn: "Chúng tôi cộng các xác suất chữ cái sai của mỗi đoạn đọc và giữ các đoạn có tổng nhỏ hơn 1. Còn lại 768 trong 1 000 đoạn đọc."
:::

::: answer exr:f6-09-back-to-a-score
24,6, thấp hơn trung bình của các điểm mười điểm.
:::

::: solution exr:f6-09-back-to-a-score
$530.8 / 154000 = 0.00345$, nằm giữa 0,01 (điểm 20) và 0,001 (điểm 30). Hàm có một dòng, `return -10 * math.Log10(chance)`:

```text file=examples/F6/c09sol5/session.txt region=run
$ go run . lambda-reads.fastq
score of the mean chance: 24.6
```

Trung bình của các điểm, 35,2, ứng với xác suất 0,0003. Trên thang logarit, một chữ cái kém nằm thấp hơn vài điểm. Trên thang xác suất, cũng chữ cái ấy tệ hơn một trăm lần, và chính thang này trả lời câu hỏi "có bao nhiêu chữ sai?"
:::

::: answer exr:f6-09-cut-the-poor-end
954, 954, 955, 955 và 964 đoạn đọc. Việc tỉa thay đổi ít sau khi đã cắt adapter.
:::

::: hint exr:f6-09-cut-the-poor-end
Hãy dùng vòng lặp của người đồng nghiệp, và làm ngắn cả hai văn bản. Kiểm thử một đoạn đọc không có chữ cái kém và một đoạn đọc mà mọi chữ cái đều kém. So với kết quả này:

```text file=examples/F6/c09sol3/session.txt region=run
$ go run . lambda-reads.fastq
limit  0: 954 reads, 103232 letters
limit 15: 954 reads, 103208 letters
limit 20: 955 reads, 103255 letters
limit 25: 955 reads, 103247 letters
limit 30: 964 reads, 104313 letters
```

Rồi hãy hỏi cái gì đã nằm ở những phần cuối kém trước khi cắt adapter. Với giới hạn nghiêm hơn, có thể còn lại nhiều chữ cái hơn, vì một đoạn đọc đã tỉa có thể đạt quy tắc mà trước đó nó không đạt.
:::

::: answer exr:f6-09-promise-and-truth
Các điểm báo trước 67 chữ cái sai, và 187 chữ cái khác.
:::

::: hint exr:f6-09-promise-and-truth
Viết `differ(a, b string) int` cho hai văn bản dài bằng nhau, và kiểm thử nó trước. Lấy vị trí của đoạn giữa trong hệ gene trừ đi chỗ bắt đầu của nó trong đoạn đọc để tìm nơi đoạn đọc bắt đầu. So với kết quả này:

```text file=examples/F6/c09sol4/session.txt region=run
$ go run . lambda-reads.fastq lambda.fasta
816 reads compared, 96607 letters
wrong letters promised: 67
letters that differ:    187
reads set aside:        19
```

Với câu hỏi thứ ba, hãy in từng chỗ khác kèm vị trí và điểm của nó. Vài chỗ là thay đổi có thật của virus, mà nhiều đoạn đọc cùng có. Vài chỗ nằm ở những chữ cái cuối cùng, nơi một adapter bắt đầu quá muộn để được tìm thấy. Vài đoạn đọc là hai đoạn của virus nối vào nhau.
:::
