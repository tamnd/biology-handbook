---
title: Một bảng các trường hợp
source: content/F6-programming-for-biologists/06-tests/03-a-table-of-test-cases.md
source_hash: "a82bc028"
translator: agent:f6-ch06
reviewed_by: ""
---

Đây là câu trả lời cho dự đoán đầu tiên của bạn. Có người viết phần `switch` của `gcFraction` và gõ `'G', 'A'` ở chỗ phải là `'G', 'C'`. Giờ hàm đếm sai chữ. Bạn chạy bài kiểm thử với TCGA của @sec:a-known-answer-first, và nó in PASS.

TCGA có mỗi chữ một lần, nên hai chữ nào cũng làm thành một nửa. Đáp số đúng vì một lí do sai.

Vậy bạn cần những trường hợp nào? Hãy tìm ba loại:

- loại thường gặp, một hai trường hợp ở khoảng giữa, như TTAGGG. Các *telomere*, tức hai đầu mút của nhiễm sắc thể chúng ta, mang sáu chữ này lặp đi lặp lại, và telomere của cả 91 loài có xương sống trong một nghiên cứu cũng vậy [@meyne1989]. Ba trên sáu chữ là G hoặc C;
- các mép, nơi một giá trị nhỏ nhất hoặc lớn nhất có thể. Tế bào đọc DNA của một gene thành những từ ba chữ, gọi là *codon*. TAA là từ kết thúc một protein, và nó không có G hay C nào. GCC là từ chỉ alanine, một trong những viên gạch của protein, và nó chỉ có G và C;
- những gì phải từ chối: một văn bản rỗng, chữ N cho một base không ai đọc được, và chữ U của RNA.

Bạn có thể viết cho mỗi trường hợp một hàm kiểm thử. Nhưng các trường hợp chỉ khác nhau ở ba thứ: cái tên, các chữ cái và tỉ lệ mong muốn. Đó là một cái bảng, và từ Chương 5 bạn đã biết cách viết bảng: một *slice* gồm các *struct*.

```go file=examples/F6/c06cases/main_test.go region=table
// shareCase is one row of the table: a name, the letters, and the
// share of G and C that we counted by hand.
type shareCase struct {
    name string
    dna  string
    want float64
}

func TestGCFractionTable(t *testing.T) {
    cases := []shareCase{
        {"start codon", "ATG", 1.0 / 3},
        {"stop codon", "TAA", 0},
        {"codon of alanine", "GCC", 1},
        {"telomere", "TTAGGG", 0.5},
    }
    for _, c := range cases {
        t.Run(c.name, func(t *testing.T) {
            got, err := gcFraction(c.dna)
            if err != nil {
                t.Fatalf("%s gives an error: %v", c.dna, err)
            }
            if math.Abs(got-c.want) > 1e-9 {
                t.Errorf("%s: got %.3f, want %.3f",
                    c.dna, got, c.want)
            }
        })
    }
}
```

Mỗi hàng của bảng gồm một cái tên, các chữ cái, và tỉ lệ G và C mà ta đã đếm bằng tay. Có một mảnh mới. `t.Run` cho mỗi trường hợp một bài kiểm thử nhỏ của riêng nó. Nó nhận tên của trường hợp và một hàm không tên, viết ngay tại chỗ, nói phải làm gì với trường hợp ấy. Hôm nay, bạn cứ chép dạng của dòng đó.

Phép so sánh cũng mới. Một phần ba không có dạng chính xác trong máy, nên bài kiểm thử không hỏi hai số có bằng nhau không. Nó hỏi khoảng cách giữa hai số có nhỏ hơn `1e-9`, tức một phần tỉ, hay không.

Giờ hãy cho cái bảng chạy trên hàm đếm sai chữ. Phần `| head -9` chuyển kết quả sang một chương trình nhỏ của cửa sổ lệnh, chỉ cho hiện chín dòng đầu:

```text file=examples/F6/c06cases/session.txt region=table-fails
$ go test | head -9
--- FAIL: TestGCFractionTable (0.00s)
    --- FAIL: TestGCFractionTable/start_codon (0.00s)
        main_test.go:31: ATG: got 0.667, want 0.333
    --- FAIL: TestGCFractionTable/stop_codon (0.00s)
        main_test.go:31: TAA: got 0.667, want 0.000
    --- FAIL: TestGCFractionTable/codon_of_alanine (0.00s)
        main_test.go:31: GCC: got 0.333, want 1.000
    --- FAIL: TestGCFractionTable/telomere (0.00s)
        main_test.go:31: TTAGGG: got 0.667, want 0.500
```

TCGA thì đạt, còn cả bốn hàng của bảng đều hỏng. Codon kết thúc cho `0.667`: hai trên ba chữ được đếm, mà TAA có hai chữ A. Codon của alanine cho `0.333`: chữ G được đếm, còn hai chữ C thì không. Bốn chỗ hỏng đứng cạnh nhau dẫn bạn tới hai chữ A và C.

Một hàng đơn lẻ vẫn có thể mù trước một lỗi, như TCGA. Vì vậy các hàng nên khác nhau càng nhiều càng tốt.

## Hãy kiểm thử cả lời từ chối

Một hàm phải biết nói không thì cần một bài kiểm thử cho tiếng không ấy. Ở đây bài kiểm thử báo hỏng khi hàm đưa ra một con số:

```go file=examples/F6/c06cases/main_test.go region=refuse
func TestGCFractionRefuses(t *testing.T) {
    for _, dna := range []string{"", "GATNACA", "GAUUACA"} {
        got, err := gcFraction(dna)
        if err == nil {
            t.Errorf("%q: got %g, want an error", dna, got)
        }
    }
}
```

GAUUACA là một đoạn RNA, trong đó U đứng ở chỗ của T. `gcFraction` có nên nhận nó hay không là do bạn quyết định. Bài kiểm thử ghi quyết định ấy lại, để không ai vô tình đổi nó đi.

**Đổi một dòng.** Thêm hàng `{"cut site of Taq I", "TCGA", 0.5}` (chỗ cắt của Taq I) vào bảng. Trong hai hàm, hàm đúng và hàm gõ nhầm, hàm nào vượt qua hàng này?

::: check chk:f6-06-blind-case
Một lần gõ nhầm làm hàm đếm C và T thay cho G và C. Trong các hàng ATG, TAA, GCC và TTAGGG, hàng nào hỏng, và chúng cho ra bao nhiêu?
:::

::: check chk:f6-06-edges-of-warmth
Hãy chọn bốn trường hợp cho một bảng kiểm thử của `degreeDays` với nền là 10. Một trường hợp có nhiệt độ đúng bằng 10. Hãy cho đáp số mong muốn của từng trường hợp.
:::
