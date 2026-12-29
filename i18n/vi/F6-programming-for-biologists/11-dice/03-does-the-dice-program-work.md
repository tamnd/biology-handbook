---
title: Chương trình xúc xắc có chạy đúng không?
source: content/F6-programming-for-biologists/11-dice/03-does-the-dice-program-work.md
source_hash: "13e553b3"
translator: agent:f6-ch11
reviewed_by: ""
---

Một người làm vườn tách 8 000 hạt đậu khỏi quả, và một chương trình làm y như vậy trên màn hình. Bao nhiêu hạt bị nhăn? Ở Chương 6, Kiểm thử, mỗi đáp số đều được tính tay. Ở đây đáp số thay đổi theo số mầm. Nhưng F4 cho ta biết khoảng giữa của mọi đáp số có thể có, và ngẫu nhiên thường đi xa khỏi đó đến đâu.

::: example ex:f6-11-room-for-chance (8 000 hạt đậu có thể đi xa đến đâu?)
Số mong đợi: một phần tư của 8 000, tức là 2 000 hạt nhăn.

Với một hạt, đếm 1 nếu nó nhăn và 0 nếu không. Phương sai của số này là $\frac{1}{4} \times \frac{3}{4} = \frac{3}{16}$. Với 8 000 hạt không ảnh hưởng đến nhau, các phương sai cộng lại thành $8000 \times \frac{3}{16} = 1500$.

Độ lệch chuẩn là căn bậc hai của nó, $\sqrt{1500} = 38.7$ hạt. Bốn lần như thế là 155.
:::

Vậy một chương trình đúng gần như luôn cho từ 1 845 đến 2 155 hạt nhăn. Đó là một điều kiểm thử được:

```go file=examples/F6/c11peas/main_test.go region=test
func TestWrinkled(t *testing.T) {
    const seed, peas = 1, 8000
    dice := rand.New(rand.NewPCG(seed, 1))
    n := wrinkled(dice, peas)
    // 2,000 expected. Four standard deviations are 155.
    if n < 2000-155 || n > 2000+155 {
        t.Errorf("seed %d: %d wrinkled, want 1845 to 2155", seed, n)
    }
}
```

```text file=examples/F6/c11peas/session.txt region=pass
$ go test
PASS
ok      peas    0.454s
```

Vì sao là bốn độ lệch chuẩn mà không phải hai? Với giới hạn hai, một chương trình đúng sẽ bị báo hỏng với 1 trong 22 số mầm, và chẳng bao lâu bạn thôi không nghe tiếng báo động nữa. Với bốn, con số ấy là khoảng 1 trong 17 000 số mầm. Và vì số mầm nằm ngay trong bài kiểm thử, cùng một bài sẽ đạt hôm nay và cả năm sau.

## Một lỗi mà bài kiểm thử tìm ra

Bài kiểm thử có tìm ra được gì không? Người ta nói đậu của Mendel ra "ba trên một". Khi vội, câu ấy biến thành một phần ba:

`if dice.Float64() < 1.0/3 {`

Quả đậu trông vẫn ra quả đậu. Bài kiểm thử thì đếm:

```text file=examples/F6/c11peas/session.txt region=fail
$ go test
--- FAIL: TestWrinkled (0.93s)
    main_test.go:16: seed 1: 2624 wrinkled, want 1845 to 2155
FAIL
exit status 1
FAIL    peas    1.444s
```

Như thế là thừa khoảng 16 độ lệch chuẩn. "Ba trên một" nghĩa là ba hạt trơn đi với một hạt nhăn, vậy là một trong bốn. @fig:f6-11-spread vẽ hai chương trình cùng với phần ngẫu nhiên của chúng.

::: figure fig:f6-11-spread {fig=f6-11-spread width=1 alt="Một đồ thị theo số hạt nhăn. Ngọn đồi hẹp quanh 2 000, xác suất 1/4, nằm trong một dải nhạt ghi kiểm thử cho qua. Ngọn đồi thứ hai quanh 2 667, xác suất 1/3, nằm xa bên ngoài."}
Điều mà ngẫu nhiên làm với 8 000 hạt đậu, được tính chính xác. Dải màu là khoảng mà bài kiểm thử cho phép.
:::

Với 8 hạt, hai ngọn đồi sẽ nằm chồng lên nhau. Một bài kiểm thử có quá ít lần gieo gặp đúng cái khó của một thí nghiệm có quá ít con vật: nó nói mọi thứ đều ổn, vì nó không thể thấy điều gì khác. @exr:f6-11-small-test cho biết một bài kiểm thử cần bao nhiêu hạt.

Không phải mọi thứ trong một chương trình xúc xắc đều do ngẫu nhiên. Một quả 0 hạt thì rỗng, và một quả 8 hạt có 8 chữ. Cùng số mầm cho cùng quả đậu cả hai lần. Hãy kiểm thử những điều ấy trước, vì ở đó đáp số là chính xác.

## Trở lại với nhà động vật học

26 306 lần gieo mười hai con xúc xắc của Weldon là 315 672 con. Với một con xúc xắc cân đối, mặt năm hoặc mặt sáu có xác suất $\frac{1}{3}$. Độ lệch chuẩn của tỉ lệ trong ngần ấy con là

$$\sqrt{\frac{\frac{1}{3} \times \frac{2}{3}}{315672}} = 0.00084 .$$

Ông được 0,3377 thay vì 0,3333, tức là hơn 0,0044 [@dimitriadis2016dice]. Đó là 5,2 độ lệch chuẩn. Xúc xắc cân đối chỉ đi lạc xa như vậy khoảng hai lần trong mười triệu loạt gieo như thế. Vậy đó không phải trò chơi của ngẫu nhiên: có cái gì đó hơi nghiêng về phía các mặt lớn. Các con số không cho biết đó là xúc xắc, bàn tay hay sổ ghi. Năm 2009, Zacariah Labby để một cỗ máy lặp lại cả 26 306 lần gieo [@labby2009dice], và các tỉ lệ ra gần với xúc xắc cân đối [@dimitriadis2016dice].

## Xúc xắc thật đấu với chương trình

Đây là 120 lần gieo con xúc xắc của máy, làm năm lượt. Hàm đếm trong một *slice* có bảy chỗ, để mặt 6 có chỉ số 6, còn chỗ có chỉ số 0 thì bỏ trống:

```go file=examples/F6/c11die/main.go region=count
// countFaces throws a die and counts how often each face comes up.
// counts[1] belongs to the face 1, and counts[0] must stay 0.
func countFaces(dice *rand.Rand, throws int) []int {
    counts := make([]int, 7)
    for range throws {
        face := dice.IntN(6) + 1
        counts[face]++
    }
    return counts
}
```

```text file=examples/F6/c11die/session.txt region=run
$ go run .
seed    1    2    3    4    5    6
   1   22   21   20   22   12   23
   2   19   25   17   20   22   17
   3   18   19   21   25   21   16
   4   13   23   13   25   28   18
   5   24   13   15   22   27   19
```

Số mong đợi là 20 cho mỗi mặt. Vậy mà chính con xúc xắc của máy có lần ra 12 và có lần ra 28. Hãy nhớ điều này khi bạn phán xét con xúc xắc của mình.

:::: lab lab:f6-11-real-die (Xúc xắc thật đấu với chương trình) {kind=home kit=kitchen hazard=0 minutes=40 replicates=2 control="cùng 120 lần gieo đó bằng chương trình, với năm số mầm chọn từ trước" people=none}
*Câu hỏi.* Bạn có phân biệt được một con xúc xắc thật với con xúc xắc của chương trình nhờ số đếm của 120 lần gieo không?

*Dự đoán của bạn.* Hãy viết ra số đếm lớn nhất và nhỏ nhất mà bạn chờ đợi.

::: safety
Con xúc xắc nhỏ đủ để gây hóc. Hãy để nó xa trẻ dưới bốn tuổi và vật nuôi, và khi nó rơi thì tìm ngay trên sàn. Không có nguy hiểm nào khác.
:::

*Bạn cần.* Một con xúc xắc, một cái cốc, một chiếc đĩa có gờ, giấy và bút chì, và chương trình của mục này.

*Các bước.*

1. Mỗi lần gieo, lắc cốc ba lần, úp nó xuống đĩa, và đọc mặt trên. Hãy quyết định ngay bây giờ sẽ làm gì với con xúc xắc văng khỏi đĩa hoặc tựa vào gờ.
2. Gieo 60 lần và gạch một vạch cho mỗi mặt trong một bảng sáu cột. Cho tay nghỉ, rồi gieo thêm 60 lần, gạch vào hàng thứ hai.
3. Viết ra năm số mầm. Chỉ sau đó mới chạy chương trình với chúng.
4. Chép sáu số đếm của bạn lên một dải giấy, và năm hàng của chương trình lên năm dải khác. Trộn lên. Hỏi một người khác xem dải nào là của xúc xắc thật.

*Phân tích.* Độ lệch chuẩn của một số đếm là $\sqrt{120 \times \frac{1}{6} \times \frac{5}{6}} = 4.1$. Ba lần như thế về mỗi phía của 20 cho khoảng từ 8 đến 32. Một con xúc xắc cân đối có một mặt nào đó ra khỏi khoảng này trong khoảng 14 trên 1 000 lần làm thí nghiệm. Có số đếm nào của bạn nằm ngoài không? Nếu một mặt ra nhiều trong 60 lần đầu, nó có ra nhiều trong 60 lần sau không?

*Điều gì có thể sai.* Lắc quá ngắn thì xúc xắc còn nằm gần mặt trước đó. Mắt mỏi thì gạch nhầm cột. Và phép thử này yếu: một con xúc xắc ra mặt sáu một lần trong năm lần gieo vẫn hầu như luôn lọt qua.

*Dọn dẹp.* Cất xúc xắc về hộp trò chơi của nó. Không có rác.

::::

::: check chk:f6-11-red-test
Bài kiểm thử một chương trình xúc xắc của người bạn cứ khoảng một tuần lại hỏng một lần, và đạt khi chạy lại. Hãy nêu hai điều trong bài kiểm thử có thể là nguyên nhân.
:::
