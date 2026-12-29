---
title: Đoạn đọc có khớp với hệ gene không?
source: content/F6-programming-for-biologists/09-quality/07-does-the-read-fit-the-genome.md
source_hash: "80b32399"
translator: agent:f6-ch09
reviewed_by: ""
---

Một quy tắc có thể được viết cẩn thận mà vẫn là một quy tắc kém. Làm sao bạn biết? Với phage lambda, bạn có thể hỏi chính virus: lấy từng đoạn đọc và xem nó có trong hệ gene đã công bố hay không.

## Một phép thử mà máy làm được

Một chữ cái sai sẽ làm hỏng chỗ khớp của cả đoạn đọc. Vì vậy ta lấy 25 chữ cái ở giữa nó. Nếu chúng có ở đâu đó trong hệ gene, đoạn đọc đến từ virus. Phải tìm trên cả hai mạch, vì một đoạn đọc của mạch kia trông giống trình tự bổ sung đảo ngược của tệp (Chương 8, Trình tự).

Làm bằng tay, ở cỡ nhỏ: hệ gene là `AAGATTACACC` và đoạn là `TGTAA`. Để nguyên như thế thì không có. Nhưng trình tự bổ sung đảo ngược của nó là `TTACA`, và trình tự này thì có, từ chữ cái 5 trở đi. Vậy đoạn này khớp, trên mạch kia.

```go file=examples/F6/c09fit/main.go region=fits
// fits says whether the middle 25 letters of a read stand in the
// genome, on one strand or on the other.
func fits(letters, genome string) bool {
    if len(letters) < 25 {
        return false
    }
    start := (len(letters) - 25) / 2
    piece := letters[start : start+25]
    return strings.Contains(genome, piece) ||
        strings.Contains(genome, reverseComplement(piece))
}
```

Dấu `||` nghĩa là "hoặc". Chương trình đặt câu hỏi này cho từng đoạn trong 1 000 đoạn đọc, và áp dụng cả hai quy tắc của mục trước cho nó.

```text file=examples/F6/c09fit/session.txt region=run
$ go run . lambda-reads.fastq lambda.fasta
kept    fits    whole reads   adapter cut first
true    true            750                 912
true    false            18                  42
false   true            167                   5
false   false            65                  41
```

## Quy tắc làm mất gì

Hãy nhìn hàng thứ ba. Đoạn đọc bị để riêng, nhưng nó khớp với virus. Đó là một đoạn đọc tốt bị mất. Quy tắc cho cả đoạn đọc làm mất 167 đoạn như thế. Quy tắc cắt trước làm mất 5. @fig:f6-09-thousand-reads vẽ mỗi đoạn đọc thành một chấm.

::: figure fig:f6-09-thousand-reads {fig=f6-09-thousand-reads width=1 alt="Hai ô, mỗi ô 1 000 chấm, bên trái là quy tắc cho cả đoạn đọc, bên phải là quy tắc sau khi cắt. Mỗi ô có phần trên, giữ lại, và phần dưới, để riêng. Chấm đặc khớp với hệ gene, vòng rỗng thì không. Phần dưới bên trái có nhiều chấm đỏ, là các đoạn đọc tốt bị mất, còn phần dưới bên phải chỉ có năm."}
Cùng 1 000 đoạn đọc dưới hai quy tắc. Chấm đặc là một đoạn đọc có 25 chữ cái ở giữa nằm trong hệ gene của phage lambda, vòng rỗng là một đoạn đọc có phần giữa không nằm trong đó. Chấm đỏ là các đoạn đọc tốt mà quy tắc đã để riêng.
:::

Vậy đây là cái giá của sự cẩn thận. Một quy tắc nghiêm để lại các đoạn đọc tốt, còn thiệt hại nằm ở đống bên kia. Với các đoạn đọc của một loài cây hiếm, bạn sẽ vứt đi khoảng một phần năm số đoạn đọc tốt, và bạn sẽ không biết điều đó.

Khi có cắt, 42 đoạn đọc đạt quy tắc mà không khớp. Vài đoạn có thể có một chữ cái sai trong 25 chữ ở giữa, và những đoạn khác có thể đến từ vi khuẩn. Chương trình của chúng ta không phân biệt được.

## Chữ cái không phải là lỗi

Bạn thấy trong một đoạn đọc một chữ cái khác với hệ gene. Đó là lỗi của máy, hay virus trong giọt nước khác với virus trong tệp?

Hãy lấy một chỗ, chữ cái 37 742 của hệ gene. Tệp có chữ C ở đó, và ngay trước nó là mười hai chữ cái `TGAGAATTTTTG`. Chương trình `c09change` tìm cột mốc này trong mọi đoạn đọc và trên cả hai mạch. Nó in ra chữ cái kế tiếp kèm điểm của chữ ấy.

```text file=examples/F6/c09change/session.txt region=run
$ go run . lambda-reads.fastq TGAGAATTTTTG
read  31  T  score 38  from the other strand
read  70  T  score 39  from the other strand
read 332  T  score 34  as in the genome file
read 349  T  score 39  from the other strand
read 688  T  score 39  from the other strand
read 714  T  score 39  from the other strand
```

Sáu đoạn đọc đi qua chỗ này, và cả sáu nói T. Các điểm đều từ 34 trở lên, nên một chữ T đơn lẻ sẽ sai ít hơn một lần trong 2 000 lần. Và cả sáu nhất trí, trên cả hai mạch. Vài đoạn có thể là bản sao của cùng một đoạn DNA, nhưng có ít nhất ba chỗ bắt đầu khác nhau. Lỗi không nhất trí như vậy. Virus trong giọt nước có chữ T.

Điều này kiểm tra được. Phage lambda mà các phòng thí nghiệm mua khác với hệ gene trong kho lưu trữ ở vài chữ cái đã biết, và một trong số đó chính là chữ này, 37 742, C thành T [@carr2020]. Nó nằm trong gene của một protein giữ cho virus ngủ yên bên trong vi khuẩn. Trên khoảng 37 °C, protein bị đổi này hỏng, và virus thức dậy [@valdezcruz2010]. Một chữ cái, và bạn đã đọc nó bằng chương trình của chính mình.

::: principle prin:f6-09-agreement (Lỗi thì tản mát, thay đổi thì nhất trí) {scope="nhiều đoạn đọc của cùng một chỗ, từ các đoạn DNA riêng biệt của một mẫu có ít biến dị" evidence=lab:f6-09-lambda-reads}
Một chỗ khác trong một đoạn đọc, với điểm kém, nhiều khả năng là lỗi của việc đọc. Một chỗ khác mà mọi đoạn đọc cùng có, với điểm tốt và từ cả hai mạch, nhiều khả năng nằm trong DNA. Các bản sao của một đoạn có chung lỗi của nó, nên chúng chỉ được tính là một nhân chứng.
:::

**Đổi một dòng.** Chạy chương trình với cột mốc `AGGTTCTAAGCT` hoặc `CCATTATCGCCT`. Các chữ cái đứng sau chúng là C và G trong tệp hệ gene. Các đoạn đọc nói gì?

::: lab lab:f6-09-lambda-reads (Một quy tắc cho đoạn đọc làm mất gì?) {kind=data data=lambda-reads hazard=0 minutes=60 people=none}
*Câu hỏi.* Giới hạn và độ dài ngắn nhất làm thay đổi ra sao những gì bạn giữ, những gì bạn mất, và những gì lọt qua?

*Dự đoán của bạn.* Bạn hạ giới hạn từ 2 xuống 0,5. Bạn sẽ mất thêm bao nhiêu đoạn đọc tốt? Hãy viết ra một con số.

::: safety
Không có nguy hiểm nào ngoài màn hình. Cứ mười phút hãy rời mắt khỏi nó một lần.
:::

*Bạn cần.* Chương trình `c09fit`, tệp `lambda-reads.fastq`, tệp `lambda.fasta` của bộ dữ liệu `lambda-genome`, và giấy kẻ ô. Mỗi lần chạy mất vài giây, và phần lớn một giờ là để suy nghĩ.

*Các bước.*

1. Chạy `c09fit` như nó đang có, và kiểm tra rằng bạn nhận được bảng của mục này.
2. Trong hàm `good`, đổi giới hạn thành 0,5, rồi 2, rồi 5. Mỗi lần, viết ra giấy bốn con số của cột "adapter cut first" (cắt adapter trước).
3. Đưa giới hạn về 1. Đổi độ dài ngắn nhất thành 50, rồi 100, và lại viết các con số ra.
4. Vẽ số đoạn đọc tốt bị mất theo số đoạn đọc không khớp mà lọt qua, mỗi lần đặt một chấm. Viết các giá trị đã đặt cạnh chấm.

*Cần nhìn gì.* Trong hai con số, giới hạn hay độ dài, số nào dời các chấm đi xa hơn? Có cách đặt nào tốt nhất theo cả hai hướng không?

*Điều gì có thể sai.* Bốn con số của một cột phải cộng lại thành 1 000. Nếu không, bạn đã đổi nhiều hơn một dòng.

*Tiếp theo.* Dời 25 chữ cái từ giữa đoạn đọc về cuối đoạn. Hãy dự đoán trước con số nào tăng.
:::

::: check chk:f6-09-one-read-differs
Ở một chỗ, một trong ba mươi đoạn đọc khác với hệ gene, và kí hiệu dưới chữ cái này là `+`. Bạn kết luận gì?
:::
