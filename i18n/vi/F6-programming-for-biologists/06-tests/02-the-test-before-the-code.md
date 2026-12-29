---
title: Bài kiểm thử đi trước mã
source: content/F6-programming-for-biologists/06-tests/02-the-test-before-the-code.md
source_hash: "0beb1825"
translator: agent:f6-ch06
reviewed_by: ""
---

Một hạt ngô nằm trong đất lạnh và chờ. Dưới khoảng \qty{10}{°C}, cây hầu như không lớn. Trên mức đó, một ngày ấm làm lá mọc nhanh hơn một ngày mát. Vì vậy người trồng ngô không đếm ngày. Họ đếm độ ấm: nhiệt độ trung bình của mỗi ngày cao hơn mức nền \qty{10}{°C} bao nhiêu thì ngày đó cho bấy nhiêu *độ-ngày* (degree-day), rồi cộng các ngày lại.

Một đêm \qty{12}{°C} và một ngày \qty{24}{°C} có trung bình là 18, cao hơn nền 8. Ngày ấy cho 8 độ-ngày. Chương trình có vẻ đã rõ: lấy trung bình của nhiệt độ thấp nhất và cao nhất, rồi trừ đi 10.

Khoan viết nó đã. Hãy viết bài kiểm thử trước. Muốn có bài kiểm thử, bạn cần một đáp số tính tay. Mùa xuân đêm còn lạnh, nên hãy lấy một đêm \qty{4}{°C} và một ngày \qty{20}{°C}. Đáp số là bao nhiêu?

- Trung bình của 4 và 20 là 12, cao hơn nền 2. Vậy đáp số là 2.
- Nhưng một cây đã đứng yên ở \qty{10}{°C} thì ở \qty{4}{°C} cũng đứng yên. Nó không co lại trong đêm lạnh. Vậy đêm được tính là 10. Trung bình của 10 và 20 là 15, cao hơn nền 5. Vậy đáp số là 5.

@fig:f6-06-degree-days đặt hai cách hiểu cạnh nhau. Đây không phải là một câu đố mẹo. Năm 1997, Gregory McMaster và Wallace Wilhelm cho thấy các nhà nghiên cứu đã dùng cả hai cách hiểu dưới cùng một cái tên. Với lúa mì và ngô, kết quả có thể cách xa nhau: tới 83 % với lúa mì, và nhiều hơn nữa với ngô. Họ đề nghị mọi tác giả nói rõ mình dùng cách nào [@mcmaster1997].

::: figure fig:f6-06-degree-days {fig=f6-06-degree-days width=1 alt="Hai đồ thị nhiệt độ trong cùng 24 giờ, với một đường đứt nét ở mức nền 10 độ. Nhiệt độ xuống 4 vào ban đêm và lên 20 vào ban ngày. Ở đồ thị a, cái lạnh bị trừ vào độ ấm: phần diện tích dưới nền được tô và ghi dấu trừ, phần trên nền ghi dấu cộng, kết quả là 2 độ-ngày. Ở đồ thị b, cái lạnh được tính bằng mức nền: chỉ phần trên nền được tô, kết quả là 5 độ-ngày."}
Một ngày thời tiết của cây ngô, hiểu theo hai cách. Đường cong chỉ là hình phác. Các con số bên dưới được tính từ nhiệt độ thấp nhất và cao nhất, như người trồng ngô vẫn làm.
:::

Bạn chưa viết một dòng nào của hàm mà đã tìm ra câu hỏi quyết định kết quả của nó. Đó là cái lợi của việc viết bài kiểm thử trước.

Chúng ta chọn cách hiểu thứ hai, vì nó nói đúng điều cây làm. Giờ hãy ghi nó vào `main_test.go`:

```go file=examples/F6/c06warmth/main_test.go region=test
// Maize, base 10 °C. The plant stands still in the cold night and
// grows in the day, so the cold may not take warmth away.
func TestDegreeDaysColdNight(t *testing.T) {
    got := degreeDays(4, 20, 10)
    if got != 5 {
        t.Errorf("degreeDays(4, 20, 10) = %g; want 5", got)
    }
}
```

Chú thích ghi lại quyết định: cây ngô có nền 10 °C, nó đứng yên trong đêm lạnh và lớn vào ban ngày, nên cái lạnh không được lấy đi độ ấm. Hàm thì chưa có, nên bài kiểm thử không thể đạt. Cứ chạy nó đi:

```text file=examples/F6/c06warmth/session.txt region=missing
$ go test
# warmth [warmth.test]
./main_test.go:6:9: undefined: degreeDays
FAIL    warmth [build failed]
```

Đây là bước đầu trong ba bước: máy cũng thấy là còn thiếu một thứ. Bây giờ hãy viết hàm đầu tiên nảy ra trong đầu, với một dòng bên trong: `return (night+day)/2 - base`. Bài kiểm thử chạy, báo hỏng, và nói `degreeDays(4, 20, 10) = 2; want 5`.

Số 2 của cách hiểu thứ nhất đây rồi. Trên màn hình, trông nó sẽ chẳng có gì lạ. Chỗ sửa là kê một cái sàn bên dưới cả hai nhiệt độ:

```go file=examples/F6/c06warmth/main.go region=floor
// degreeDays gives the warmth of one day above base, in °C
// times days. The plant stands still below base, so a night or
// a day that is colder counts as base.
func degreeDays(night, day, base float64) float64 {
    if night < base {
        night = base
    }
    if day < base {
        day = base
    }
    return (night+day)/2 - base
}
```

Giờ `go test` in PASS. Những thay đổi của `night` và `day` ở lại bên trong hàm, vì hàm làm việc trên bản sao (Chương 4, Hàm). Chú thích phía trên hàm nay cho người lạ biết các con số của bạn theo cách hiểu nào: đêm hoặc ngày lạnh hơn nền thì tính bằng nền.

::: algorithm alg:f6-06-test-first (Kiểm thử trước, mã sau)
1. Chọn một đầu vào nhỏ và tính tay đáp số. Nếu không tính được thì câu hỏi còn chưa rõ, và không chương trình nào làm nó rõ thay bạn.
2. Viết bài kiểm thử, chạy nó, và thấy nó hỏng.
3. Viết vừa đủ mã để nó đạt, rồi chạy lại.
4. Dọn mã cho gọn trong khi bài kiểm thử canh chừng. Rồi lấy trường hợp tiếp theo.
:::

**Đổi một dòng.** Đổi `if night < base` thành `if night > base`, và đoán xem bài kiểm thử nói gì với đêm 4 độ và ngày 20 độ.

::: check chk:f6-06-which-days
Với những ngày nào thì hai cách hiểu cho cùng một đáp số?
:::
