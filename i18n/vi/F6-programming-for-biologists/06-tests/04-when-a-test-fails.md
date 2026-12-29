---
title: Khi một bài kiểm thử hỏng
source: content/F6-programming-for-biologists/06-tests/04-when-a-test-fails.md
source_hash: "925482ca"
translator: agent:f6-ch06
reviewed_by: ""
---

Ngày 9 tháng 9 năm 1947, những người làm việc với một chiếc máy tính lớn ở Cambridge, bang Massachusetts, tìm ra vì sao một rơ-le của máy không chạy. Một con bướm đêm đã kẹt trong đó. Họ lấy con bướm ra, dán nó vào sổ ghi chép, và viết bên cạnh: "First actual case of bug being found", trường hợp đầu tiên thật sự tìm thấy con bọ [@chmmoth]. Kĩ sư vốn đã gọi lỗi của máy là "bug", nghĩa là con bọ, và con bướm đêm này là con bọ thật đầu tiên.

Việc đi tìm lỗi cũng có tên. **Gỡ lỗi** là công việc tìm ra nguyên nhân của một kết quả sai trong chương trình rồi sửa nó. Những lỗi như thế không bay từ ngoài vào. Chính chúng ta đã gõ ra chúng.

Có một cách tìm rất bình tĩnh, và người làm sinh học biết rõ nó. Hãy coi lỗi như một nguyên nhân chưa biết trong thí nghiệm: quan sát, thu nhỏ trường hợp, cắt đôi các khả năng, và mỗi lần chỉ đổi một thứ.

## Nấm men dưới tấm lưới

Bạn muốn biết trong \qty{1}{mL} dịch nuôi có bao nhiêu tế bào nấm men. Bạn dùng buồng đếm của Chương 4, Hàm: trên mỗi ô vuông lớn có \qty{0.1}{mm^3}, nên 10 000 ô như thế làm thành \qty{1}{mL}. Dịch nuôi đặc quá không đếm được, nên trước hết bạn trộn \qty{1}{mL} dịch với \qty{9}{mL} nước.

Một ví dụ với số bịa ra: bốn ô vuông có 52, 48, 55 và 45 tế bào. Tính tay:

- trung bình là 200 / 4 = 50 tế bào trên mỗi ô;
- hỗn hợp có 50 nhân 10 000 = 500 000 tế bào trong \qty{1}{mL};
- \qty{1}{mL} dịch nuôi đã thành \qty{10}{mL} hỗn hợp, vậy dịch nuôi đặc gấp 10 lần: 5 000 000 tế bào trong \qty{1}{mL}.

Chương trình làm đúng như thế, với hàm `mean` của Chương 5, Nhiều thứ cùng lúc. Hàm `timesDiluted` cho biết hỗn hợp loãng hơn dịch nuôi bao nhiêu lần, còn `cellsPerML` cho số tế bào trong \qty{1}{mL} dịch nuôi từ các số đếm trên từng ô.

```go file=examples/F6/c06chamber/testdata/fault.go region=cells
// timesDiluted tells how many times weaker the mixture is than
// the culture.
func timesDiluted(cultureML, waterML float64) float64 {
    return waterML / cultureML
}

// cellsPerML gives the yeast cells in 1 mL of the culture. counts
// holds the cells over each large square of the chamber.
func cellsPerML(counts []float64,
    cultureML, waterML float64) (float64, error) {
    perSquare, err := mean(counts)
    if err != nil {
        return 0, err
    }
    mixture := perSquare * 10000 // 10,000 squares hold 1 mL
    return mixture * timesDiluted(cultureML, waterML), nil
}
```

Bạn biến phép tính tay thành một bài kiểm thử, với bốn số đếm, 1, 9, và đáp số mong muốn 5000000. Và nó hỏng (`| head -2` chỉ cho hiện hai dòng đầu):

```text file=examples/F6/c06chamber/session.txt region=fail
$ go test | head -2
--- FAIL: TestCellsPerML (0.00s)
    main_test.go:14: got 4500000 cells in 1 mL; want 5000000
```

## Năm bước tới chỗ lỗi

**Đọc thông báo, và nhìn con số.** Nó bằng chín phần mười đáp số đúng. Một tỉ số là một dấu vết: sai 10 hay 1 000 lần thì hãy ngờ đơn vị, còn một số âm thì hãy ngờ phép trừ bị đổi chỗ.

**Thu nhỏ trường hợp.** Lấy dịch nuôi nhỏ nhất mà bạn nghĩ ra được: một ô, một tế bào, không có nước. Khi đó đáp số phải là 10 000. Ta thêm bài kiểm thử này và gọi nó chạy theo tên:

```text file=examples/F6/c06chamber/session.txt region=small
$ go test -run TestOneCell | head -2
--- FAIL: TestOneCell (0.00s)
    main_test.go:28: got 0 cells in 1 mL; want 10000
```

Giờ thì cái lỗi kêu thật to: trong buồng đếm có một tế bào, mà chương trình không tìm thấy tế bào nào.

**Nhìn vào khoảng giữa.** Kết quả đi qua ba trạm: trung bình, hỗn hợp, dịch nuôi. Hãy in giá trị ở giữa, và một nửa con đường được loại trừ ngay. Trong chốc lát, dòng `fmt.Println("cells in 1 mL of the mixture:", mixture)` được chèn vào dưới `mixture`:

```text file=examples/F6/c06chamber/session.txt region=look
$ go test -run TestOneCell | head -3
cells in 1 mL of the mixture: 10000
--- FAIL: TestOneCell (0.00s)
    main_test.go:28: got 0 cells in 1 mL; want 10000
```

Hỗn hợp thì đúng. Vậy lỗi đứng sau nó, như @fig:f6-06-search-strip cho thấy. Chỉ còn lại một hàm: `timesDiluted`.

::: figure fig:f6-06-search-strip {fig=f6-06-search-strip width=1 alt="Ba bước của cuộc tìm kiếm từ trái sang phải, nối bằng mũi tên. Một, buồng đếm: một tấm lưới có một tế bào nấm men, và 1 tế bào trên một ô, với dấu kiểm. Hai, hỗn hợp: một ống có ít tế bào và 10 000 tế bào trong 1 mL, với dấu kiểm, và một kính lúp soi vào chỗ này trước tiên. Ba, dịch nuôi: một chiếc bình, có 0 tế bào trong 1 mL ở chỗ phải là 10 000, với dấu gạch chéo. Dấu ngoặc dưới hai bước đầu ghi đã loại trừ, và dấu ngoặc dưới bước thứ ba ghi lỗi nằm ở đây."}
Đường đi của trường hợp nhỏ nhất qua chương trình. Nhìn vào khoảng giữa một lần là loại trừ được mọi thứ đứng trước nó.
:::

**Sửa một thứ.** Hàm lấy nước chia cho dịch nuôi: 9 chia 1 được 9, và 0 chia 1 được 0. Nhưng một phần dịch nuôi và chín phần nước làm thành mười phần. Người ta cũng hay nhầm như vậy khi đang cầm pipet trong tay. Chỗ sửa chỉ là một dòng: `return (cultureML + waterML) / cultureML`.

**Giữ bài kiểm thử lại.** Bỏ dòng in giá trị ở giữa đi, rồi chạy tất cả các bài kiểm thử. Chúng đều đạt, và chương trình cho 5000000 tế bào trong \qty{1}{mL}. Trường hợp nhỏ, một tế bào và không có nước, ở lại trong tệp. Nếu lỗi ấy quay lại, bài kiểm thử sẽ đón nó ngay ở cửa.

Khi bí, hãy kể cho một người bạn, một chậu cây hay một con vịt cao su nghe từng dòng làm gì. Nhiều lỗi rơi ra trong lúc bạn nói, vì khi ấy bạn đọc điều đang được viết ở đó, chứ không phải điều bạn định viết.

**Đổi một dòng.** Trong hàm đã sửa, hãy viết `cultureML - waterML` ở chỗ của tổng. Bài nào trong hai bài kiểm thử sẽ hỏng, và nó nhận được số nào?

::: lab lab:f6-06-three-planted-faults (Ba lỗi được gài sẵn) {kind=activity kit=kitchen hazard=0 minutes=40 people=none}
*Câu hỏi.* Có ba lỗi giấu trong một chương trình nhỏ. Bạn có tìm ra cả ba bằng kiểm thử không?

*Dự đoán của bạn.* Chương trình đếm số lượt chim ghé một máng thức ăn, từ 6 giờ sáng, theo từng giờ. Các con số là bịa ra. Hãy đọc hàm cuối cùng, `main`, và tính tay xem chương trình phải in gì. Viết ba đáp số ra trước khi nhìn kết quả của nó.

::: safety
Hoạt động này không có nguy hiểm gì ngoài màn hình và bàn phím.
:::

*Bạn cần.* Một máy tính có Go, giấy và bút chì. Chương trình nằm ở `examples/F6/c06feeder` trong các tệp của bộ sách này, hoặc bạn tự gõ lại.

```go file=examples/F6/c06feeder/main.go region=program
// Visits of birds to a feeder, hour by hour. Made-up numbers.
package main

import "fmt"

func total(visits []int) int {
    sum := 0
    for i := 1; i < len(visits); i++ {
        sum += visits[i]
    }
    return sum
}

// busiestHour: visits[0] is for the hour that starts at 6:00.
func busiestHour(visits []int) int {
    best := 0
    for i := range visits {
        if visits[i] > best {
            best = i
        }
    }
    return best + 6
}

func percentBefore(visits []int, hour int) float64 {
    early := total(visits[:hour-6])
    return 100 * float64(early) / float64(total(visits)-early)
}

func main() {
    visits := []int{0, 3, 9, 14, 8, 5, 2, 1}
    fmt.Println("visits:", total(visits))
    fmt.Println("busiest hour:", busiestHour(visits))
    fmt.Printf("before 9:00: %.1f%%\n", percentBefore(visits, 9))
}
```

*Các bước.*

1. Chạy chương trình và so từng dòng với đáp số của bạn. Có bao nhiêu dòng sai?
2. Viết cho mỗi hàm trong ba hàm một bài kiểm thử, với một trường hợp nhỏ mà bạn tính nhẩm được. Hai hay ba giờ có chim ghé là đủ.
3. Chạy các bài kiểm thử. Lấy một bài hỏng, và thu trường hợp của nó nhỏ hơn nữa.
4. Nhìn vào khoảng giữa, sửa một thứ, rồi chạy lại tất cả các bài.
5. Khi tất cả đã đạt, hãy thử mỗi hàm với một *slice* mà giờ đầu tiên là giờ đông nhất.

*Điều cần quan sát.* Với mỗi hàm, ghi lại trường hợp nào đã tìm ra lỗi, và kết quả của cả chương trình có để lộ lỗi ấy hay không.

*Cái gì có thể sai.* Bạn nhìn thấy một lỗi trong lúc gõ và sửa nó ngay. Hãy vẫn viết bài kiểm thử, và xem nó hỏng khi lỗi còn đó.

*Tiếp theo.* Hãy tự gài một lỗi vào một chương trình đang đúng, rồi đưa nó cho một người bạn.
:::

::: check chk:f6-06-feeder-faults
Bạn đã tìm ra ba lỗi nào trong hoạt động này, và những trường hợp nào làm lộ chúng? Có một lỗi không để lại dấu vết nào trong kết quả của cả chương trình. Lỗi nào, và vì sao?
:::
