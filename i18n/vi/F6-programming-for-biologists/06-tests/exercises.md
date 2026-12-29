---
title: Bài tập
source: content/F6-programming-for-biologists/06-tests/exercises.md
source_hash: "c39d2754"
translator: agent:f6-ch06
reviewed_by: ""
---

Một sao là bài ngắn, ba sao là một dự án nhỏ. Hãy tính đáp số mong muốn trên giấy trước khi chạy bất cứ thứ gì.

::: exercise exr:f6-06-read-the-ratio {level=1 kind=data}
Ba phiên bản của `gcFraction` chạy với TTAGGG, nơi đáp số mong muốn là 0,5. Phiên bản thứ nhất cho 0,1667, phiên bản thứ hai cho 3 và phiên bản thứ ba cho 0,6. Với mỗi phiên bản, hãy nêu một lỗi có thể cho ra con số ấy.
:::

::: exercise exr:f6-06-codon-distances {level=1 kind=computation}
Hãy tính tay khoảng cách Hamming.

1. ATG và ATA
2. ATG và TAC
3. GCC và CCG
4. GATTACA và GATCACA
5. ATG và ATGA
:::

::: exercise exr:f6-06-three-spring-days {level=1 kind=computation}
Ba ngày của cây ngô, với nền \qty{10}{°C}. Các đêm có 12, 8 và \qty{3}{°C}, các ngày có 20, 18 và \qty{9}{°C}. Hãy tính độ-ngày của từng ngày và tổng của chúng, theo cả hai cách hiểu của @sec:the-test-before-the-code. Bạn sẽ chọn ngày nào cho một bài kiểm thử, và vì sao không phải ngày thứ nhất?
:::

::: exercise exr:f6-06-tests-for-mean {level=1 kind=context}
Chương 5 đã viết `mean(xs []float64) (float64, error)`. Hãy chọn bốn trường hợp cho bảng kiểm thử của nó, kèm đáp số mong muốn. Một trường hợp phải tìm ra được lỗi chia tổng theo kiểu số nguyên, và một trường hợp phải bị từ chối.
:::

::: exercise exr:f6-06-fruit-classes {level=2 kind=context}
Hàm `fruitClass(massGrams float64)` phân loại xoài. Dưới \qty{100}{g} nó nói "small" (nhỏ), từ \qty{100}{g} đến hết \qty{200}{g} là "medium" (vừa), và trên mức đó là "large" (lớn). Hãy chọn càng ít trường hợp càng tốt, sao cho mọi chỗ nhầm ở mép đều bị tìm ra: `<` thay cho `<=`, hoặc một giới hạn sai. Hàm nên từ chối những khối lượng nào?
:::

::: exercise exr:f6-06-which-test-catches {level=2 kind=data}
Có sẵn bốn bài kiểm thử cho `gcFraction`: TCGA muốn 0,5, GCC muốn 1, TAA muốn 0, và TTAGGG muốn 0,5. Cũng có sẵn bốn phiên bản hỏng:

1. nó chỉ đếm G;
2. nó đếm A và T;
3. nó luôn chia cho 4, dù độ dài là bao nhiêu;
4. nó đặt số đếm bằng 1 thay vì cộng thêm 1.

Hãy lập một bảng bốn hàng bốn cột, và ghi vào mỗi ô phiên bản ấy cho ra bao nhiêu, bài kiểm thử có tìm ra lỗi hay không. Bài kiểm thử nào tìm ra nhiều nhất? Sau đó hãy nghĩ ra một lỗi mà bài ấy không tìm được.
:::

::: exercise exr:f6-06-cannot-fail {level=2 kind=context}
Một đồng nghiệp tự hào về bài kiểm thử này. Nó đạt, dù hàm được thử là hàm đầu tiên của @sec:the-test-before-the-code, hàm cho 2 với ngày này.

```go file=examples/F6/c06solselfcheck/main_test.go region=self
func TestDegreeDaysItself(t *testing.T) {
    want := degreeDays(4, 20, 10)
    got := degreeDays(4, 20, 10)
    if got != want {
        t.Errorf("got %g; want %g", got, want)
    }
}
```

Vì sao nó đạt? Hãy đổi một dòng để bài kiểm thử có thể hỏng.
:::

::: exercise exr:f6-06-flea-heart {level=2 kind=computation}
Con rận nước *Daphnia magna* trong suốt đến mức bạn nhìn thấy tim nó đập dưới kính hiển vi. Trong một ví dụ với số bịa ra, bạn đếm được 45 nhịp trong \qty{15}{s}. Hãy viết trước một bài kiểm thử cho hàm `beatsPerMinute(beats, seconds float64) (float64, error)`, rồi viết hàm, rồi viết bài kiểm thử thứ hai cho trường hợp chưa có thời gian nào trôi qua.
:::

::: exercise exr:f6-06-stranger {level=2 kind=data}
Hàm này được tìm thấy trong một thư mục ghi khối lượng của chim non, cân ngay trong tổ vào mỗi buổi sáng. Tên của nó chẳng nói lên điều gì.

```go file=examples/F6/c06solstranger/main.go region=stranger
func f(xs []float64) int {
    for i := 1; i < len(xs); i++ {
        if xs[i] < xs[i-1] {
            return i
        }
    }
    return -1
}
```

Hãy đi theo nó bằng tay với các *slice* 2, 5, 9, 8 và 3, 3, 4 và với một *slice* rỗng. Nó tính ra cái gì, và -1 nghĩa là gì? Hãy đặt cho nó một cái tên tốt hơn, và viết ra bốn trường hợp cho một bảng kiểm thử.
:::

::: exercise exr:f6-06-shortest-way {level=2 kind=derivation}
Hãy dùng @prop:f6-06-differences-distance để chỉ ra rằng $d(x, z)$ không bao giờ nhỏ hơn hiệu giữa $d(x, y)$ và $d(y, z)$. CCAATT cách nhãn của ao 2 một khoảng là 1, và nhãn này cách nhãn của ao 1 một khoảng là 5. Không cần so sánh, bạn biết gì về CCAATT và ao 1?
:::

::: exercise exr:f6-06-two-wrong-letters {level=2 kind=derivation}
Các nhãn cách nhau 3 thì chịu được một chữ sai. Các nhãn phải cách nhau bao xa để một đoạn có hai chữ sai vẫn gần nhãn của chính nó hơn mọi nhãn khác? Hãy nêu lí do theo cách của @sec:a-rule-for-every-input. Rồi cho quy tắc với $k$ chữ sai.
:::

::: exercise exr:f6-06-all-in-a-day {level=2 kind=estimation}
Máy tính của bạn thử được một tỉ từ DNA mỗi giây. Nó cần bao lâu cho mọi từ dài 10, 15 và 20 chữ? Độ dài lớn nhất mà nó làm xong trong một ngày là bao nhiêu? Điều này nói gì về một hàm dùng cho cả gene dài 1 000 chữ?
:::

::: exercise exr:f6-06-two-claims {level=2 kind=context}
Hãy xét hai câu sau, lấy từ phần phương pháp của một báo cáo.

1. "Chương trình có 40 bài kiểm thử, tất cả đều đạt, nên các kết quả của nó là đúng."
2. "Chúng tôi chạy chương trình trên dữ liệu của một phòng thí nghiệm khác và nhận được giá trị trung bình họ đã công bố, \qty{41.2}{mm}, vốn được phòng thí nghiệm ấy tính bằng phần mềm khác."
:::

::: exercise exr:f6-06-rules-for-mean {level=3 kind=derivation}
Hãy tìm ba quy tắc mà giá trị trung bình giữ với mọi danh sách số. Hãy nghĩ tới giá trị nhỏ nhất và lớn nhất, tới thứ tự, và tới điều xảy ra khi bạn cộng cùng một số vào mỗi giá trị. Hãy viết cho một trong ba quy tắc một bài kiểm thử theo tính chất, tự tạo đầu vào bằng vòng lặp. Cẩn thận với `==` giữa hai giá trị kiểu `float64`.
:::

::: exercise exr:f6-06-lost-letter {level=3 kind=context}
Máy đọc DNA đôi khi làm mất một chữ, và khi đó mọi chữ đứng sau dồn sang trái một chỗ. Hãy lấy nhãn AAGAGG nối với đoạn TTACG, bỏ chữ thứ ba, rồi lại cắt lấy sáu chữ đầu. Nó cách nhãn đúng bao xa? Hãy thử thêm ba trường hợp nữa, và mô tả xem một khoảng cách tốt hơn cho loại lỗi này phải đếm cái gì. Nó nên giữ những quy tắc nào trong ba quy tắc?
:::
