---
title: Lời giải
source: content/F6-programming-for-biologists/06-tests/solutions.md
source_hash: "9f90e3cd"
translator: agent:f6-ch06
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-06-ready
1. Vào `share` là số 0, và vào `err` là một giá trị lỗi kèm một thông báo: chữ N ở chỗ thứ 7 không phải A, C, G hay T.
2. Một `float64` chỉ lưu gần đúng phần lớn các số thập phân. Hai cách tính dẫn tới cùng một số có thể khác nhau ở những chữ số cuối.
3. Bằng `for _, c := range cases`. Mỗi vòng, `c` giữ một bản sao của một *struct*, và bạn lấy các trường của nó bằng `c.name` và tương tự.
:::

## Tự kiểm

::: answer chk:f6-06-errorf-or-fatalf
Hai. Thông báo thứ nhất báo lỗi. Bài kiểm thử chạy tiếp, `got` giữ số 0, nên thông báo thứ hai nói rằng nó nhận được 0 và muốn 0,5.
:::

::: answer chk:f6-06-which-days
Khi cả đêm lẫn ngày đều không lạnh hơn mức nền. Khi đó không nhiệt độ nào phải nâng lên.
:::

::: answer chk:f6-06-blind-case
Giờ C và T được đếm. TAA có một chữ T trên ba chữ và cho 0,333 thay vì 0: hỏng. GCC có hai chữ C và cho 0,667 thay vì 1: hỏng. TTAGGG có hai chữ T trên sáu và cho 0,333 thay vì 0,5: hỏng. ATG có một chữ T trên ba và cho một phần ba, đúng như mong muốn: nó đạt vì một lí do sai.
:::

::: answer chk:f6-06-edges-of-warmth
Chẳng hạn: một ngày ấm, 12 và 24, muốn 8. Một đêm lạnh, 4 và 20, muốn 5. Một ngày lạnh suốt, 2 và 8, muốn 0. Một đêm đúng bằng 10 và một ngày 20 muốn 5.
:::

::: answer chk:f6-06-feeder-faults
Tính tay: 42 lượt; giờ đông nhất bắt đầu lúc 9 giờ, với 14 lượt; trước 9 giờ có 12 lượt, bằng 28,6 % của 42. Chương trình đã in:

```text file=examples/F6/c06feeder/session.txt region=run
$ go run .
visits: 42
busiest hour: 11
before 9:00: 40.0%
```

- `total` bắt đầu từ `i := 1` và bỏ mất giờ đầu tiên. Kết quả vẫn là 42, vì lúc 6 giờ không có con chim nào tới. Một bài kiểm thử với `[]int{4, 1}` muốn 5 và nhận được 1.
- `busiestHour` so số lượt với `best`, mà `best` là chỗ của một giờ. Nó phải so với `visits[best]`. Một bài kiểm thử với `[]int{1, 9, 3}` muốn 7 và nhận được 8.
- `percentBefore` chia cho số lượt đến muộn chứ không chia cho tất cả. Một bài kiểm thử với `[]int{1, 3}` và giờ 7 muốn 25. Nó nhận được 0 khi lỗi trong `total` còn đó, và 33,3 sau khi lỗi ấy đã sửa. Lỗi này đã đổi khuôn mặt của lỗi kia, nên mỗi lần hãy chỉ sửa một thứ.
:::

::: answer chk:f6-06-rule-for-share
Chẳng hạn: tỉ lệ không bao giờ dưới 0 và không bao giờ trên 1. Nó không đổi khi bạn đảo ngược thứ tự các chữ cái.
:::

::: answer chk:f6-06-three-holes
(a) là một đầu vào mà không ai nghĩ tới. (b) là một cái sai mà bài kiểm thử cùng mắc với chương trình: một quả trứng nặng khoảng \qty{60}{g}, và cả hai lần, con số 60 đều đến từ cùng một ghi chép sai. (c) là một câu hỏi đã không được đặt ra.
:::

::: answer chk:f6-06-two-filters
Trong 10 000 lỗi, 100 lỗi lọt qua lần thứ nhất, và cứ 50 lỗi trong số này thì 1 lỗi lọt qua lần thứ hai: còn 2 lỗi. Ở đây ta giả định rằng lần thứ hai bắt những lỗi mà lần thứ nhất bỏ sót cũng tốt như bắt mọi lỗi khác. Nếu cả hai cùng mù trước một loại lỗi, số lỗi còn lại sẽ nhiều hơn 2.
:::

## Nhớ lại

::: answer chk:f6-06-recall
1. Nó tìm ra văn bản trái với quy tắc của ngôn ngữ, như thiếu một dấu nháy hay một cái tên không tồn tại. Nó không tìm ra một câu sai sự thật hay một con số sai.
2. Máy chỉ lưu gần đúng 0,1 và 0,2, vì nó đếm theo cơ số hai chứ không theo cơ số mười. Hãy so khoảng cách của hai số với một số nhỏ như `1e-9`.
3. Từ 0 đến 11.
4. Không có giá trị nào thì không có trung bình. Số 0 sẽ trông như một số 0 đo được.
5. Cái cây mới là đơn vị mà bạn muốn nói tới. Đo nhiều lần trên một chiếc lá cho bạn biết về chiếc lá ấy và về dụng cụ đo.
:::

## Bài tập

::: answer exr:f6-06-read-the-ratio
Số đếm dừng ở 1; thiếu phép chia; số đếm bị chia cho 5 thay vì 6.
:::

::: solution exr:f6-06-read-the-ratio
0,1667 là một phần sáu: chỉ một chữ được đếm, như với `count = 1`. 3 là số đếm đúng khi chưa chia. 0,6 là ba phần năm: độ dài bị lấy thiếu một, như với `len(s)-1`.
:::

::: answer exr:f6-06-codon-distances
1, 3, 2, 1, và không có khoảng cách.
:::

::: solution exr:f6-06-codon-distances
ATG và ATA khác nhau ở chữ cuối. ATG và TAC khác nhau ở cả ba chữ. GCC và CCG có chung chữ C ở giữa và khác nhau ở hai chữ còn lại. GATTACA và GATCACA khác nhau ở chữ thứ tư. ATG và ATGA dài khác nhau, nên khoảng cách Hamming không xác định, và `hammingDistance` trả về một lỗi.
:::

::: answer exr:f6-06-three-spring-days
Cách hiểu thứ nhất: 6, 3 và -4, tổng là 5. Cách hiểu thứ hai: 6, 4 và 0, tổng là 10.
:::

::: solution exr:f6-06-three-spring-days
Ngày thứ nhất: trung bình của 12 và 20 là 16, cao hơn nền 6 theo cả hai cách hiểu. Ngày thứ hai: trung bình của 8 và 18 là 13, vậy là 3; khi có sàn, trung bình của 10 và 18 là 14, vậy là 4. Ngày thứ ba: trung bình của 3 và 9 là 6, vậy là -4; khi có sàn, cả hai được tính là 10, vậy là 0. Ngày thứ nhất là một bài kiểm thử kém, vì cả hai cách hiểu đều cho 6. Ngày thứ hai phân biệt được hai cách hiểu, và ngày thứ ba cho thấy đáp số có thể thành số âm hay không.
:::

::: answer exr:f6-06-tests-for-mean
Chẳng hạn `{2, 4, 9}` muốn 5, `{7}` muốn 7, `{1, 2}` muốn 1,5, và `{}` muốn một lỗi.
:::

::: solution exr:f6-06-tests-for-mean
Trường hợp thứ nhất là loại thường gặp, và 15 / 3 thì nhẩm được. Một giá trị duy nhất là *slice* nhỏ nhất có trung bình. Với số nguyên, 3 / 2 bằng 1, nên 1,5 tìm ra lỗi này. *Slice* rỗng phải bị từ chối.
:::

::: answer exr:f6-06-fruit-classes
99,9 nhỏ, 100 vừa, 200 vừa, 200,1 lớn. Từ chối 0 và mọi thứ dưới 0.
:::

::: solution exr:f6-06-fruit-classes
Mỗi mép cần giá trị nằm đúng trên mép và một giá trị sát bên phía kia. Giá trị 100 tìm ra `<=` đứng ở chỗ của `<`, và 200 tìm ra `<` đứng ở chỗ của `<=`. Các giá trị 99,9 và 200,1 tìm ra những giới hạn bị gõ sai một chút. Không quả xoài nào có khối lượng bằng 0 hoặc nhỏ hơn, nên một giá trị như thế là lỗi của chiếc cân hoặc của người gõ, và hàm nên trả về một lỗi.
:::

::: answer exr:f6-06-which-test-catches
GCC tìm ra cả bốn. Nó không tìm ra một phiên bản đếm mọi chữ cái, còn TAA thì tìm ra phiên bản đó.
:::

::: solution exr:f6-06-which-test-catches
| Phiên bản | TCGA, 0,5 | GCC, 1 | TAA, 0 | TTAGGG, 0,5 |
| --- | --- | --- | --- | --- |
| chỉ đếm G | 0,25, tìm ra | 0,33, tìm ra | 0 | 0,5 |
| đếm A và T | 0,5 | 0, tìm ra | 1, tìm ra | 0,5 |
| chia cho 4 | 0,5 | 0,75, tìm ra | 0 | 0,75, tìm ra |
| số đếm đặt bằng 1 | 0,25, tìm ra | 0,33, tìm ra | 0 | 0,17, tìm ra |

GCC tìm ra nhiều nhất, vì mọi chữ của nó đều phải được đếm, và nó có cả hai loại chữ.
:::

::: answer exr:f6-06-cannot-fail
Đáp số mong muốn lấy từ chính hàm ấy. Hãy viết `want := 5.0`, tính bằng tay.
:::

::: solution exr:f6-06-cannot-fail
Bài kiểm thử gọi cùng một hàm hai lần với cùng một đầu vào. Hai kết quả bằng nhau, dù hàm tính ra cái gì đi nữa. Với `want := 5.0`, bài kiểm thử báo hỏng và nói rằng nó nhận được 2.
:::

::: answer exr:f6-06-flea-heart
45 nhịp trong \qty{15}{s} là 180 nhịp trong một phút.
:::

::: solution exr:f6-06-flea-heart
\qty{15}{s} là một phần tư phút, vậy 4 nhân 45 = 180. Bài kiểm thử so với 180, và bài thứ hai gọi `beatsPerMinute(45, 0)` rồi báo hỏng khi `err` là `nil`. Rồi đến hàm:

```go file=examples/F6/c06solpulse/main.go region=pulse
// beatsPerMinute turns a count of beats in some seconds into beats
// in one minute. It gives an error when no time has passed.
func beatsPerMinute(beats, seconds float64) (float64, error) {
    if seconds <= 0 {
        return 0, fmt.Errorf("no time to count in: %g s", seconds)
    }
    return beats / seconds * 60, nil
}
```

Cả hai bài đều đạt. Nếu thiếu ba dòng đầu trong hàm, nó sẽ chia cho 0 và báo một nhịp tim vô hạn.
:::

::: answer exr:f6-06-stranger
Chỗ của giá trị đầu tiên nhỏ hơn giá trị đứng ngay trước nó, đếm từ 0, và -1 khi không có giá trị nào như thế. Một cái tên tốt là `firstLoss` (lần sụt đầu tiên).
:::

::: solution exr:f6-06-stranger
Vòng lặp bắt đầu từ 1, vì trước giá trị đầu tiên không có gì. Với ba *slice*, chương trình in:

```text file=examples/F6/c06solstranger/session.txt region=run
$ go run .
3
-1
-1
```

Vậy con chim thứ nhất sụt cân vào buổi sáng thứ tư, tức là ở chỗ số 3. Bốn trường hợp cho bảng:

- 2, 5, 9, 8 muốn 3, với lần sụt ở cuối;
- 5, 4, 6, 2 muốn 1, vì lần sụt đầu tiên mới tính, không phải lần thứ hai;
- 3, 3, 4 muốn -1, vì khối lượng bằng nhau không phải là sụt;
- *slice* rỗng muốn -1.
:::

::: answer exr:f6-06-shortest-way
Dùng quy tắc thứ ba hai lần, một lần cho đường từ $x$ tới $y$ đi qua $z$, và một lần cho đường từ $z$ tới $y$ đi qua $x$.
:::

::: solution exr:f6-06-shortest-way
Quy tắc thứ ba đúng với ba trình tự bất kì, ở bất kì vai nào. Đường từ $x$ tới $y$ đi qua $z$ cho $d(x, y) \le d(x, z) + d(z, y)$, vậy $d(x, z) \ge d(x, y) - d(y, z)$. Tương tự, đường từ $z$ tới $y$ đi qua $x$ cho $d(x, z) \ge d(y, z) - d(x, y)$. Một trong hai vế phải chính là hiệu đã bỏ dấu, và đó là điều cần chỉ ra.

Vậy CCAATT cách nhãn của ao 1 ít nhất là 5 - 1 = 4, và bạn không cần so hai thứ ấy với nhau chút nào.
:::

::: answer exr:f6-06-two-wrong-letters
Ít nhất là 5 với hai chữ sai, và ít nhất là $2k + 1$ với $k$ chữ sai.
:::

::: solution exr:f6-06-two-wrong-letters
Gọi $x$ là nhãn đúng, $z$ là một nhãn khác, và $p$ là đoạn có nhiều nhất $k$ chữ sai, vậy $d(x, p) \le k$. Quy tắc thứ ba cho $d(x, z) \le d(x, p) + d(p, z)$, vậy $d(p, z) \ge d(x, z) - k$. Nếu các nhãn cách nhau ít nhất $2k + 1$ thì $d(p, z) \ge k + 1$, lớn hơn $d(x, p)$. Với $k = 2$, ta cần khoảng cách 5, và với $k = 1$ thì đó là số 3 của chương này.
:::

::: answer exr:f6-06-all-in-a-day
Khoảng \qty{1}{ms}, \qty{1}{s} và 18 phút. Độ dài lớn nhất trong một ngày là 23.
:::

::: solution exr:f6-06-all-in-a-day
Có $4^{10}$, khoảng một triệu từ dài 10 chữ, mất một phần nghìn giây. Có $4^{15}$, khoảng $1.07 \times 10^{9}$ từ dài 15 chữ: khoảng \qty{1}{s}. Với 20 chữ thì lâu gấp $4^5 = 1024$ lần, tức 1 100 giây hay 18 phút. Một ngày có 86 400 giây, vậy là $8.64 \times 10^{13}$ từ. $4^{23}$ bằng $7.0 \times 10^{13}$, còn vừa, và $4^{24}$ bằng $2.8 \times 10^{14}$, không vừa nữa. Một gene dài 1 000 chữ nằm rất xa bên ngoài tất cả những con số này. Hãy thử hàm với mọi từ ngắn và với vài đoạn dài.
:::

::: answer exr:f6-06-two-claims
Câu thứ nhất nói quá. Câu thứ hai là bằng chứng tốt, cho một bộ dữ liệu.
:::

::: solution exr:f6-06-two-claims
1. Số lượng bài kiểm thử nói lên rất ít, và "tất cả đều đạt" chỉ nói về đầu vào của chúng. Một câu tốt hơn nói rõ chúng so với những đáp số đã biết, những mép và những quy tắc nào.
2. Ở đây đáp số mong muốn có nguồn gốc riêng: người khác và phần mềm khác. Điều đó đáng giá hơn nhiều bài kiểm thử của cùng một tác giả. Nhưng đó vẫn chỉ là một bộ dữ liệu, và hai chương trình cùng dùng một định nghĩa sai thì khớp nhau mà cùng sai.
:::

::: answer exr:f6-06-rules-for-mean
Chẳng hạn: trung bình không bao giờ dưới giá trị nhỏ nhất và không bao giờ trên giá trị lớn nhất; thứ tự không quan trọng; khi mỗi giá trị tăng thêm $c$ thì trung bình tăng thêm $c$.
:::

::: hint exr:f6-06-rules-for-mean
Hãy tạo các *slice* ba số bằng ba vòng lặp từ -5 đến 5, như `allCodons` làm với các chữ cái. Với quy tắc thứ nhất, hãy tìm số nhỏ nhất và số lớn nhất trong ba số bằng `if`, và cho phép lệch `1e-9` ở cả hai đầu. Với quy tắc về thứ tự, hãy so trung bình của `{a, b, c}` với trung bình của `{c, a, b}`. Với quy tắc thứ ba, hãy cộng 7 vào mỗi số. Một hàm trung bình lúc nào cũng trả về giá trị đầu tiên vẫn giữ hai trong ba quy tắc, nên hãy giữ thêm một đáp số đã biết.
:::

::: answer exr:f6-06-lost-letter
Đoạn ấy giờ bắt đầu bằng AAAGGT, cách AAGAGG một khoảng là 3, dù chỉ có một chuyện trục trặc.
:::

::: hint exr:f6-06-lost-letter
AAGAGGTTACG bỏ chữ thứ ba là AAAGGTTACG. Sau chữ bị mất, mỗi chỗ so hai chữ vốn chẳng bao giờ đi với nhau. Một khoảng cách tốt hơn sẽ đếm số bước ít nhất từ từ này sang từ kia, trong đó mỗi bước đổi, thêm hoặc bỏ một chữ. Hãy thử trên các từ ngắn xem nó có giữ ba quy tắc không: từ ATG sang AG mất mấy bước, và quay về mất mấy bước?
:::
