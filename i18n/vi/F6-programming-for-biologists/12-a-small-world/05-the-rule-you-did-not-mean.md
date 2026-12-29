---
title: Quy tắc mà bạn không định viết
source: content/F6-programming-for-biologists/12-a-small-world/05-the-rule-you-did-not-mean.md
source_hash: "941de42f"
translator: agent:f6-ch12
reviewed_by: ""
---

Một người nông dân thả gà ra ăn ở một cái máng, và ngày nào cũng mở cùng một cửa chuồng trước tiên. Hãy hình dung đàn gà sau cánh cửa ấy béo lên thế nào. Không ai quyết định ưu ái chúng. Điều đó sinh ra từ thứ tự của các cửa.

Chương trình của bạn chứa mọi quy tắc mà bạn định viết, và cả vài quy tắc mà bạn không định viết, và không thông báo lỗi nào cho bạn biết. Đây là hai quy tắc như thế, và một cách để tìm thêm.

## Lưới ô thay đổi trong lúc đang được đọc

Ở @sec:gliders-on-the-grid, hàm `next` tạo một lưới mới cho các câu trả lời. Một người bạn thấy thế là lãng phí và đổi một dòng:

```go file=examples/F6/c12false/main.go region=fault
after := g
```

Nó biên dịch được. Nhưng từ Chương 5, Nhiều thứ cùng lúc, bạn biết rằng dòng này tạo hai cái tên cho một hàng ô nhớ, và ở đây là cho cả một lưới. Chương trình chơi một đèn nháy theo cả hai cách, bên trái với một lưới mới (`a new grid`), bên phải với cùng một lưới (`the same grid`):

```text file=examples/F6/c12false/session.txt region=run
$ go run .
steps 0 to 3, a new grid       | the same grid
.....  .....  .....  .....     | .....  .....  .....  .....
.....  ..#..  .....  ..#..     | .....  ..##.  ..##.  ..##.
.###.  ..#..  .###.  ..#..     | .###.  .#.#.  ..##.  ..##.
.....  ..#..  .....  ..#..     | .....  .....  .....  .....
.....  .....  .....  .....     | .....  .....  .....  .....
```

Bên trái, nó nháy. Bên phải, nó thành một hình lệch ở bước 1, và từ bước 2 trở đi là một khối không bao giờ thay đổi nữa. Quy tắc trong `lives` vẫn thế. Hãy đi theo cái máy trong @fig:f6-12-in-place.

::: figure fig:f6-12-in-place {fig=f6-12-in-place width=1 alt="Dải trên: một hàng ba ô sống trở thành một cột ba ô trong một lưới mới. Dải dưới: cùng khởi đầu ấy, được thay đổi tại chỗ từng hàng một. Ở hàng 1, hai ô thành sống thay vì một, và kết cục là một hình lệch. Một khung đánh dấu ô sai đầu tiên."}
Một bước của đèn nháy. Phía trên, các câu trả lời đi vào một lưới mới. Phía dưới, chúng đi vào chính lưới đang được đọc. Khung đánh dấu ô đầu tiên nhận câu trả lời sai.
:::

Máy đi từng hàng, và trong mỗi hàng đi từ trái sang phải. Ở hàng 1, nó tới ô phía trên ô giữa của đèn nháy. Ba hàng xóm sống: ô thành sống, và như vậy là đúng. Ô kế tiếp có hai hàng xóm sống trong thế giới cũ. Nhưng hàng xóm bên trái của nó vừa mới thành sống, trong cùng một lưới. Vì vậy máy đếm được ba, và ô ấy thành sống. Như vậy là sai.

Trong thế giới này, tin tức từ bên trái và từ phía trên tới trước tin tức từ bên phải và từ phía dưới. Đó là một quy tắc, và không ai định viết nó.

## Con ốc luôn đi đầu

Quy tắc thứ hai khó thấy hơn. Ta đặt 100 con ốc lên tấm kính để ô xanh trở nên hiếm, và đếm mỗi con ăn bao nhiêu trong 1 000 ngày. Mọi con có cùng quy tắc. Mỗi giờ, vòng lặp `for i := range snails` để `snails[0]` đi trước tiên và `snails[99]` đi sau cùng. Bảng ghi số bữa ăn của một con ốc trong một ngày, theo chỗ của nó trong slice (`place in slice`), với thứ tự cố định (`fixed order`) và với thứ tự mới mỗi giờ (`new order`).

```text file=examples/F6/c12order/session.txt region=run
$ go run .
seed 1, 100 snails, 1000 days
meals of one snail in a day
place in slice  fixed order  new order
      0 to 19          4.15       3.84
     20 to 39          3.98       3.84
     40 to 59          3.85       3.85
     60 to 79          3.70       3.85
     80 to 99          3.56       3.85
```

Với thứ tự cố định, một con ốc ở 20 chỗ đầu ăn 4,15 lần một ngày, và một con ở 20 chỗ cuối ăn 3,56 lần. Những con đầu được nhiều hơn 17 phần trăm. Khi hai con ốc tới một ô xanh trong cùng một giờ, con có số nhỏ hơn luôn là con được ăn. Một báo cáo về "những con ốc gặm khoẻ và gặm yếu" thật ra sẽ nói về số thứ tự của các ô nhớ.

Chỗ sửa là một dòng. `rng.Perm(100)` cho các số từ 0 đến 99 theo một thứ tự ngẫu nhiên [@gorandv2], nên mỗi giờ có thứ tự của riêng nó:

```go file=examples/F6/c12order/main.go region=fair
for _, i := range rng.Perm(len(snails)) {
    s := &snails[i]
```

Bây giờ mọi chỗ đều ăn 3,84 hoặc 3,85 lần một ngày. Trung bình trên cả 100 con ốc là 3,85 ở cả hai cột, nên người chỉ nhìn trung bình sẽ không thấy lỗi nào.

Một thứ tự cố định không phải lúc nào cũng sai. Trong một đàn thú, con khoẻ nhất rất có thể được ăn trước. Khi đó hãy viết nó ra thành một quy tắc, kèm lí do.

## Cách tìm một quy tắc mà không ai viết

Hãy hỏi chương trình những câu mà bạn đã biết câu trả lời, nhờ các quy tắc bạn định viết.

::: algorithm alg:f6-12-unmeant-rule (Tìm một quy tắc mà bạn không định viết)
1. Chơi một trường hợp nhỏ bằng tay, và so từng bước: một đèn nháy, một tàu lượn, bốn bản sao của một gene.
2. Xoay thế giới hoặc nhìn nó trong gương. Nếu quy tắc không ưu ái hướng nào, kết quả cũng phải xoay theo đúng như thế.
3. Đổi tên, đổi chỗ trong slice hoặc đổi thứ tự. Cái gì không được phép tạo ra khác biệt thì phải không tạo ra khác biệt.
4. Đặt các con số sao cho bạn biết trước kết cục: không có ốc, không mọc lại, xác suất bằng 0 hoặc bằng 1.
5. So với một ước lượng hoặc một chứng minh, và tìm lí do cho từng khác biệt.
:::

Bước thứ hai tìm ra lỗi của lưới ô: đèn nháy nhìn từ trái hay từ phải đều như nhau, còn hình ở bước 1 thì không. Bước thứ ba tìm ra lỗi của đàn ốc.

Các nhà nghiên cứu cũng gặp rắc rối ấy. Năm 1992, Martin Nowak và Robert May viết về những người chơi trên một lưới ô, giúp đỡ hoặc lừa gạt hàng xóm của mình [@nowak1992]. Một năm sau, hai người khác báo cáo rằng những kết quả như thế khác đi nhiều khi thời gian không trôi theo các bước chung [@huberman1993]. Nowak, May và một đồng tác giả trả lời rằng các kết quả chính của họ vẫn đúng khi không có bước chung [@nowak1994].

::: check chk:f6-12-mirror-the-blinker
Một chương trình thay đổi lưới tại chỗ, nhưng nó đi qua các hàng từ dưới lên và qua mỗi hàng từ phải sang trái. Không chạy chương trình, hãy cho biết hình lệch của đèn nháy sẽ khác hình trong @fig:f6-12-in-place thế nào.
:::
