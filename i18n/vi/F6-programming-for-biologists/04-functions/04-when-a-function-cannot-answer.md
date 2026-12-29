---
title: Khi hàm không thể trả lời
source: content/F6-programming-for-biologists/04-functions/04-when-a-function-cannot-answer.md
source_hash: "c25e7182"
translator: agent:f6-ch04
reviewed_by: ""
---

Phage lambda là một virus của vi khuẩn. [[dna>|DNA]] của nó có thể viết thành một văn bản dài 48 502 chữ cái, và văn bản ấy bắt đầu bằng `GGGCGGCGACCT`. Mỗi chữ cái thay cho một trong bốn loại viên gạch: A, C, G hoặc T. Trong DNA mạch kép, G đứng đối diện C, và cặp này giữ nhau chặt hơn cặp A với T. Vì vậy tỉ lệ G và C là một trong những điều đầu tiên mà nhà sinh học hỏi về một đoạn DNA.

Hãy đếm bằng tay. Mười hai chữ cái là G G G C G G C G A C C T. Có sáu chữ G và bốn chữ C, một chữ A và một chữ T. Tỉ lệ là $10/12 = 0.83$. Với vòng lặp của Chương 3, Rẽ nhánh và vòng lặp, viết hàm này rất nhanh:

```go file=examples/F6/c04firstshare/main.go region=program
// gcFraction gives the share of G and C among the letters of s.
func gcFraction(s string) float64 {
    count := 0
    for i := range len(s) {
        if s[i] == 'G' || s[i] == 'C' {
            count++
        }
    }
    return float64(count) / float64(len(s))
}
```

Ta gọi nó với mười hai chữ cái, rồi cũng các chữ ấy nhưng gõ thường, và rồi với một văn bản rỗng `""`:

```text file=examples/F6/c04firstshare/session.txt region=run
$ go run .
0.83
0.00
NaN
```

Câu trả lời đầu là đúng. Còn hai câu kia thì sao?

- `0.00` cho các chữ thường là sai. Với máy, `g` và `G` là hai kí hiệu khác nhau, nên hàm không đếm được chữ nào. Nhìn vào thì nó giống một kết quả, nhưng đó là một lời nói dối mặc áo sạch.
- `NaN` nghĩa là "not a number", không phải là số. Hàm đã chia 0 cho 0. Ít ra NaN cũng trung thực, nhưng nó không nói mình từ đâu tới, cũng không nói vì sao, và mọi phép tính có NaN lại cho ra NaN.

Hàm nên nói gì về một văn bản rỗng? Không phải 0, vì 0 là câu trả lời đúng cho `ATTA`, và cũng không phải số nào khác. Hàm cần một lối ra thứ hai.

## Giá trị thứ hai dành cho trục trặc

Trong Go, lối ra này là một kết quả thứ hai. Kiểu của nó có tên là `error`. Một **giá trị lỗi** là một giá trị cho biết rằng hàm không có đáp án, và vì sao. Khi mọi chuyện êm xuôi, nó là `nil`, từ của Go có nghĩa là "ở đây không có gì".

```go file=examples/F6/c04share/main.go region=function
// gcFraction gives the share of G and C among the letters of s,
// a number from 0 to 1. It gives an error when s is empty or
// holds a letter other than A, C, G and T.
func gcFraction(s string) (float64, error) {
    if len(s) == 0 {
        return 0, fmt.Errorf("the sequence is empty")
    }
    count := 0
    for i := range len(s) {
        switch s[i] {
        case 'G', 'C':
            count++
        case 'A', 'T':
            // a good letter, but not one that we count
        default:
            return 0, fmt.Errorf("letter %q at place %d "+
                "is not A, C, G or T", s[i], i+1)
        }
    }
    return float64(count) / float64(len(s)), nil
}
```

Hãy đọc từ trên xuống:

- Khi `len(s)` bằng 0, `return` rời khỏi hàm ngay lập tức. `fmt.Errorf` tạo một giá trị lỗi từ một văn bản. Bên cạnh nó là một số 0 mà không ai nên dùng.
- Trong vòng lặp, G và C được đếm, còn A và T được cho qua. Mọi kí hiệu khác rơi vào `default`, và hàm ra về với một lỗi. Lời báo nêu chữ cái và vị trí của nó. `fmt.Errorf` điền vào các chỗ trống như `fmt.Printf`. Ta cộng 1 vào `i`, vì nhà sinh học đếm chữ cái từ 1.
- Khi tới được dòng cuối, mọi chữ cái đều tốt. Tỉ lệ quay về cùng với `nil`.

Bên gọi bây giờ nhận hai giá trị và phải xem lỗi trước:

```go file=examples/F6/c04share/main.go region=report
// report prints the share of G and C, or why there is none.
func report(s string) {
    share, err := gcFraction(s)
    if err != nil {
        fmt.Println("no answer:", err)
        return
    }
    fmt.Printf("%.2f\n", share)
}
```

`err != nil` hỏi "có lỗi không?". Nếu có, hàm in lỗi ra rồi rời đi. Chỉ phía dưới câu hỏi này bạn mới được dùng `share`. Bạn sẽ gặp những dòng này trong mọi chương trình Go làm việc thật.

Đây là `report` với mười hai chữ cái, với các chữ ấy nhưng có chữ N ở vị trí 7, và với văn bản rỗng:

```text file=examples/F6/c04share/session.txt region=run
$ go run .
0.83
no answer: letter 'N' at place 7 is not A, C, G or T
no answer: the sequence is empty
```

Ở đâu có tỉ lệ, bạn thấy một con số. Ở đâu không có, bạn thấy một câu cho biết phải làm gì tiếp: dòng thứ hai nói chữ 'N' ở vị trí 7 không phải là A, C, G hay T, dòng thứ ba nói trình tự rỗng. @fig:f6-04-gc-answers đặt hai phiên bản cạnh nhau.

::: figure fig:f6-04-gc-answers {fig=f6-04-gc-answers width=1 alt="Một bảng với ba dải chữ cái: GGGCGGCGACCT, cũng dải ấy nhưng có chữ N được khoanh ở vị trí 7, và một dải rỗng. Trong cột chỉ có số, các câu trả lời là 0,83, 0,75 và NaN. Trong cột số hoặc lỗi, chúng là 0,83, chữ N ở vị trí 7, và trình tự rỗng."}
Ba văn bản và hai hàm. Hàm chỉ biết đưa ra số trả lời 0,75 cho văn bản thứ hai và giấu mất chữ N. Hàm có giá trị lỗi nói rõ cái gì đang cản đường.
:::

## Giá trị thứ hai bị bỏ quên

Nếu bạn quên giá trị lỗi và viết `share := gcFraction("GGGCGGCGACCT")` thì sao? Bạn nhận được một lá thư: `assignment mismatch: 1 variable but gcFraction returns 2 values`.

Bên trái chỉ có một cái tên, mà hàm trả về hai giá trị. Vậy một câu trả lời có thể thất bại không lẻn được vào chương trình của bạn. Bạn phải đặt tên cho giá trị thứ hai, và Go cũng từ chối một cái tên mới mà bạn không bao giờ dùng tới.

## Chữ nào là tốt, đó là một lựa chọn

Các máy đọc DNA ghi N ở chỗ chúng không nhận ra được chữ cái. Hàm của chúng ta từ chối chữ N. Một hàm khác có thể bỏ qua nó và đếm phần còn lại. Lựa chọn tuỳ vào câu hỏi. Điều bạn nợ người dùng hàm là một chú thích nói rõ bạn đã chọn cách nào.

::: check chk:f6-04-first-version-n
Phiên bản đầu, với một kết quả, cho gì với `GGGCGGNGACCT`? Hãy đếm bằng tay. Vì sao câu trả lời này khó nhận ra hơn NaN?
:::

::: check chk:f6-04-zero-or-error
Với mỗi câu hỏi, hãy nói 0 có phải là một câu trả lời tốt, hay cần một lỗi. (a) Tỉ lệ G và C trong `ATTA`. (b) Khối lượng trung bình của cá trong một cái lưới trống. (c) Số cá trong một cái lưới trống. (d) Số phút cho một lần nhân đôi trong một bình nuôi không tăng.
:::
