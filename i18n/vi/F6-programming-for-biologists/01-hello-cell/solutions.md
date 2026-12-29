---
title: Lời giải
source: content/F6-programming-for-biologists/01-hello-cell/solutions.md
source_hash: "dbb4abab"
translator: agent:f6-ch01
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-01-ready
1. Nó mọc một chồi, tức một tế bào mới nhỏ ở bên cạnh. Chồi lớn dần, nhận một nhân, rồi tách khỏi tế bào mẹ.
2. Nó sao chép DNA, để mỗi tế bào trong hai tế bào nhận được trọn một bộ chỉ dẫn.
3. Một người khác có cùng dữ liệu và cùng các bước sẽ nhận được cùng kết quả.
4. Nếu một bước về sau bị sai, bạn có thể bắt đầu lại từ dữ liệu đúng như lúc đo. Một bản gốc đã bị sửa không thể cho bạn biết nó từng là gì.
:::

## Tự kiểm

::: answer chk:f6-01-gaps
Chẳng hạn: bao nhiêu nấm men và bao nhiêu nước đường, đợi bao lâu và ở nhiệt độ nào, đếm những bọt khí nào, trong bao nhiêu phút. Còn phải nói thế nào là một bọt khi hai bọt nhập vào nhau.
:::

::: answer chk:f6-01-order
Một người làm được, nhờ đọc trước các dòng sau. Một cỗ máy mỗi lần nhận một dòng thì không: dòng đầu khi ấy sẽ nói về một "hình tròn thứ nhất" chưa có. Thứ tự là một phần của công thức.
:::

::: answer chk:f6-01-which-line
Chỉ dẫn thứ ba, có các kí hiệu `.-====-.`, vẽ chiếc vòng. Thiếu nó, chồi sẽ ngồi trên tế bào mẹ với một khoảng hở ở vách: sáu hàng, không có chỗ thắt.
:::

::: answer chk:f6-01-two-nuclei
Chỉ dẫn thứ năm. Chẳng hạn `fmt.Println(" (  ()  ()  )")`. Giữa hai dấu ngoặc làm vách tế bào có mười kí hiệu, như trước: hai dấu cách, một nhân gồm hai kí hiệu, hai dấu cách, nhân thứ hai, hai dấu cách.
:::

::: answer chk:f6-01-quoted-date
Chỉ dẫn thứ nhất in `1-Sep`, chỉ dẫn thứ hai in `2 + 2`. Cả hai đều là chữ, nên máy chép chúng. Nó không đọc cái thứ nhất thành một ngày, cũng không đọc cái thứ hai thành một phép cộng.
:::

::: answer chk:f6-01-order-of-lines
Màn hình hiện "It copies its DNA." trước rồi mới đến "The cell grows." Từ "It" (nó) bây giờ đứng trước tế bào mà nó nói tới, nên câu chuyện mở đầu lủng củng. Máy không nhận ra.
:::

::: answer chk:f6-01-who-notices
Chỉ có `Printn`, một cái tên nằm ngoài dấu ngoặc kép và không tồn tại. `Helo` và `stone` nằm trong phần chữ, và máy chép chúng.
:::

::: answer chk:f6-01-read-address
Bạn mở `main.go` trong thư mục đang đứng và đến dòng 12, kí hiệu 9.
:::

::: answer chk:f6-01-find-import
Thiếu dòng `import "fmt"`. Không có nó thì không có hộp công cụ mang tên `fmt`, nên cái tên ở dòng 4 không được định nghĩa. Kí hiệu 2 là chữ `f` đứng sau dấu Tab.
:::

::: answer chk:f6-01-before-running
Không chỉ dẫn nào. Trình biên dịch đọc hết văn bản trước và không tạo chương trình khi thấy một chỗ phạm luật, nên không có gì chạy cả.
:::

::: answer chk:f6-01-which-file
Gửi `main.go`, tức mã nguồn. Người ta đọc được nó, sửa được nó, và tạo được một `hellocell` mới từ nó. Tệp đã biên dịch là cho máy, và thường chỉ cho một loại máy tính.
:::

::: answer chk:f6-01-what-is-counted
Nghiên cứu đã đếm các bài báo, và chỉ những bài có danh sách tên gene trong một tệp bảng tính. Trong 30,9 % số đó, ít nhất một tên bị sai. Một bài có một tên sai trong một nghìn tên được tính như một bài có năm mươi tên sai, nên tỉ lệ các tên bị sai là một con số khác, và tờ báo không có con số ấy.
:::

## Nhớ lại

::: answer chk:f6-01-recall
1. Nó làm theo lời, theo một trong hai nghĩa, và đó không nhất thiết là nghĩa bạn định nói. Nó không hỏi lại.
2. `go mod init` kèm một cái tên, một lần cho mỗi thư mục, để tạo tệp `go.mod`; và `go run .`, để biên dịch và chạy chương trình.
3. Tệp `main.go` trong thư mục này, dòng 9, kí hiệu 3 của dòng đó.
4. Nó tìm ra một dấu ngoặc kép bị thiếu hoặc một cái tên không tồn tại. Nó không thể tìm ra một câu sai sự thật, hoặc những câu đúng đặt sai thứ tự.
5. Tệp đã tạo ra được làm từ văn bản trước đó. Nó chỉ đổi khi bạn biên dịch lại.
6. Các bài báo: phần trong 11 117 bài có danh sách gene ở tệp bảng tính mà ở đó ít nhất một tên gene đã thành ngày tháng hoặc thành số.
7. Nhìn kết quả in ra, và so nó với dự đoán của mình, trước khi tin nó.
:::

## Bài tập

::: answer exr:f6-01-dish-labels
```text file=examples/F6/c01dishes/session.txt region=run
$ go run .
Dish A: sugar, 30 °C

Dish C: no sugar, 30 °C
```
:::

::: solution exr:f6-01-dish-labels
Khi `Println` nhận nhiều đoạn chữ cách nhau bằng dấu phẩy, nó in chúng thành một hàng, giữa hai đoạn có một dấu cách. Các dấu phẩy ở ngoài dấu ngoặc kép không hiện lên màn hình, còn dấu phẩy trong `"sugar,"` thì có. Cặp ngoặc đơn rỗng in một dòng trống. Chỉ dẫn cho đĩa B đứng sau hai dấu gạch chéo, nên nó là một chú thích, và máy bỏ qua. Đây là cách quen thuộc để tắt một chỉ dẫn trong một lúc.
:::

::: answer exr:f6-01-count-the-signs
1. Kí hiệu 6. 2. Kí hiệu 14. 3. Dấu ngoặc kép thứ nhất của dòng 8.
:::

::: solution exr:f6-01-count-the-signs
Dấu Tab là kí hiệu 1, rồi `f`, `m`, `t` là các kí hiệu 2 đến 4, và dấu chấm là kí hiệu 5. `Println` có bảy chữ cái, là các kí hiệu 6 đến 12. Dấu ngoặc đơn là kí hiệu 13 và dấu ngoặc kép là kí hiệu 14.
:::

::: answer exr:f6-01-curly-marks
Trình soạn văn bản đã đổi các dấu thẳng `"` thành dấu cong. Go chỉ nhận kí hiệu thẳng làm dấu của một đoạn chữ. Hãy gõ lại cả hai dấu trong một trình soạn thảo văn bản thuần. Cũng như với SEPT1, một chương trình đã đổi thứ được gõ vào mà không nói ra.
:::

::: solution exr:f6-01-curly-marks
Thông báo cho biết hai chỗ trong dòng 6 và số của hai kí hiệu trong danh sách lớn gồm mọi chữ viết, U+201C và U+201D. Bạn sẽ đếm dấu thứ hai là kí hiệu 26, còn thông báo nói 28: trình biên dịch đếm byte, và một dấu cong chiếm ba byte, trong khi một chữ cái đơn giản chiếm một. Trên trang in, dấu cong đẹp hơn, nên trình soạn văn bản đặt chúng vào mà không hỏi. Mấy từ "in identifier" cho thấy trình biên dịch đã hiểu kí hiệu ấy thế nào: không phải là chỗ bắt đầu của một đoạn chữ, mà là một phần của một cái tên, nơi kí hiệu ấy không được phép có mặt. Cách sửa là viết chương trình trong một trình soạn thảo văn bản thuần.
:::

::: answer exr:f6-01-refuse-or-not
1. Kết quả đổi. 2. Trình biên dịch từ chối. 3. Cả hai đều không. 4. Cả hai đều không. 5. Trình biên dịch từ chối.
:::

::: solution exr:f6-01-refuse-or-not
Dấu cách của thay đổi thứ nhất là một phần của đoạn chữ, nên đỉnh của chồi lệch sang trái một ô. Không có dấu ngoặc nhọn đóng thì danh sách chỉ dẫn không có chỗ kết thúc, và như thế là phạm luật. Máy bỏ qua các chú thích, và bỏ qua dòng trống giữa các chỉ dẫn. Trong một cái tên, chữ hoa và chữ thường là hai kí hiệu khác nhau, nên `FMT` không phải là `fmt`, và nó không được định nghĩa.
:::

::: answer exr:f6-01-better-instruction
Mỗi câu một lời đáp tốt: "Vẽ một chiếc lá dài bằng ngón cái của bạn. Cuống lá chạm vào thân ở giữa chiều cao, phía bên phải." "Đặt 10 hạt giống vào đĩa, không hạt nào chạm hạt nào." "Mỗi buổi sáng, chọc ngón tay sâu 2 cm vào đất. Nếu thấy đất khô, tưới một cốc nước lên đó."
:::

::: solution exr:f6-01-better-instruction
Hãy đi qua từng dòng và hỏi: bao nhiêu, lớn chừng nào, ở đâu, khi nào, và làm sao tôi biết? Dòng thứ nhất thiếu kích thước, phía và độ cao. Dòng thứ hai thiếu một con số và một khoảng cách. Dòng thứ ba có một phép thử, "khô", mà hai người sẽ làm theo hai cách, nên nó cần một cách đo và một lúc để đo. Nếu câu trả lời của bạn giải quyết các điểm ấy theo cách khác, nó cũng tốt như thế.
:::

::: answer exr:f6-01-a-bacterium
Một chương trình có thể có và kết quả của nó:

```go file=examples/F6/c01solrod/main.go region=program
// A rod-shaped bacterium: one tail, its DNA, no nucleus.
package main

import "fmt"

func main() {
    fmt.Println("     .--------------.")
    fmt.Println("~~~~(  o  o OOO o  o )")
    fmt.Println("     '--------------'")
}
```

```text file=examples/F6/c01solrod/session.txt region=run
$ go run .
     .--------------.
~~~~(  o  o OOO o  o )
     '--------------'
```
:::

::: solution exr:f6-01-a-bacterium
Ba chỉ dẫn là đủ. Chỉ dẫn ở giữa mang chiếc đuôi, vách tế bào ở hai bên, DNA là `OOO`, và vài kí hiệu `o` nhỏ làm ribosome. Không có vòng khép kín nào quanh DNA, vì vi khuẩn không có nhân. Giấy kẻ ô có ích vì mọi kí hiệu trên màn hình rộng như nhau: hai đầu tròn khớp vào nhau khi dấu ngoặc của hàng giữa đứng ra ngoài một ô so với dấu chấm của hàng trên và hàng dưới. Nếu vách của bạn bị nghiêng, hãy đếm dấu cách ở đầu mỗi dòng.
:::

::: answer exr:f6-01-three-faults
1. Ở dòng 6, `println` viết chữ p thường, và ở dòng 7 thiếu dấu ngoặc đơn đóng. 2. Thông báo nêu dòng 7, tức dấu ngoặc. 3. Một thông báo thứ hai, về dòng 6:

```text file=examples/F6/c01repair/session.txt region=second
$ go run .
# repair
./main.go:6:6: undefined: fmt.println (but have Println)
```
:::

::: solution exr:f6-01-three-faults
Trước hết trình biên dịch kiểm tra xem văn bản có được dựng đúng như ngôn ngữ đòi hỏi không: dấu ngoặc, dấu ngoặc kép, dấu phẩy. Một dấu ngoặc bị thiếu chặn nó lại ở đó, cuối dòng 7, kí hiệu 21. Chỉ khi văn bản đã dựng đúng, nó mới tra các cái tên. Lúc ấy nó thấy `fmt.println` không tồn tại, và nó mách thêm: có một `Println`. Sau lần sửa thứ hai, chương trình in Egg, Larva, Pupa và Adult (trứng, ấu trùng, nhộng, con trưởng thành), mỗi từ một dòng. Vậy một thông báo thứ hai sau một lần sửa là tin vui, vì bạn đã đi được xa hơn.
:::

::: answer exr:f6-01-the-bud-leaves
Đổi một dòng và thêm một dòng:

```text file=examples/F6/c01soltwo/session.txt region=run
$ go run .
     .--.
    (    )
     '--'
   .------.
  (        )
 (    ()    )
  (        )
   '------'
```
:::

::: solution exr:f6-01-the-bud-leaves
Hàng thứ ba, hàng có chiếc vòng, trở thành đáy của tế bào nhỏ, `fmt.Println("     '--'")`. Một chỉ dẫn mới đứng sau nó vẽ đỉnh của tế bào lớn, `fmt.Println("   .------.")`. Các hàng khác giữ nguyên. Tế bào mới trong hình không có nhân. Bạn có thể thêm một nhân nếu thích: hàng nằm giữa hai vách của nó đủ chỗ cho hai kí hiệu, và một tế bào con thật thì có nhân trước khi rời đi.
:::

::: answer exr:f6-01-numbers-of-the-study
1. 30,9 %. 2. 7 681. 3. Khoảng 6.
:::

::: solution exr:f6-01-numbers-of-the-study
3 436 chia cho 11 117 bằng 0,3091, tức 30,9 %. Phần còn lại là 11 117 trừ 3 436, bằng 7 681. Với 20 bài báo, 0,309 nhân 20 được 6,2, tức khoảng 6. 20 bài của riêng bạn là một mẫu nhỏ, và sự ngẫu nhiên có khi cho 4, có khi cho 9. Tập F4 đã cho thấy một con số đếm như thế thay đổi nhiều thế nào từ mẫu này sang mẫu khác.
:::

::: answer exr:f6-01-nothing-changes
Hoặc tệp chưa được lưu, hoặc nó đã được lưu nhưng chưa được biên dịch lại. Lệnh `go run .` phân biệt hai trường hợp: nếu nó hiện từ mới, tệp đã được lưu và chỉ thiếu `go build`.
:::

::: solution exr:f6-01-nothing-changes
`./hellocell` khởi động một tệp đã tạo từ trước. Nó không bao giờ nhìn vào `main.go`. Lệnh `go run .` gọi trình biên dịch đọc văn bản đúng như đang được lưu. Nếu nó cũng hiện từ cũ, văn bản mới không nằm trong tệp ở thư mục này: hoặc nó chưa được lưu, hoặc nó đã được lưu ở chỗ khác. `cat main.go` cho xem trong tệp có gì. Bản thân chương trình chưa bao giờ có lỗi, nên viết lại nó không thể giúp gì.
:::

::: answer exr:f6-01-which-gene-was-it
1. `1-Sep` đến từ SEPT1 và `2-Sep` đến từ SEPT2. `1-Mar` có thể từng là MARCH1 hoặc MARC1, và trong ô không có gì nói cho bạn biết là cái nào. 2. Danh sách như lúc bảng tính chưa mở nó ra. 3. Các ngày tháng đứng cùng nhau ở một đầu.
:::

::: solution exr:f6-01-which-gene-was-it
Hai cái tên dẫn tới cùng một ngày thì không thể phân biệt được từ ngày ấy. Mô tả đầu tiên về vấn đề này đã nói thẳng: không thể hoàn tác thay đổi [@zeeberg2004]. Ngay cả với tháng 9, bạn cũng dùng hiểu biết từ bên ngoài, đó là không có kí hiệu gene nào khác trong danh sách cho ra ngày này. Vậy việc sửa chữa bắt đầu từ trước khi có tổn hại, bằng một bản sao của danh sách gốc mà không ai chỉnh sửa. Trong một cột đã sắp xếp, ngày tháng và con số đứng tách khỏi chữ, và nhìn qua hai đầu cột chỉ mất vài giây.
:::

::: answer exr:f6-01-no-message-no-fault
Một lần chạy không có thông báo cho thấy chương trình giữ đúng luật của ngôn ngữ. Chương trình có bốn câu cũng chạy không có thông báo nào, và nó nói rằng tế bào phân chia trước khi sao chép DNA. Đồng nghiệp ấy nên chạy chương trình trên vài mẫu đã biết câu trả lời rồi so sánh.
:::

::: solution exr:f6-01-no-message-no-fault
Một câu trả lời tốt nêu được trình biên dịch kiểm tra cái gì, nó không thể kiểm tra cái gì, và một cách để kiểm tra phần còn lại. Câu trả lời đã biết có thể đến từ một mẫu mà ai đó đã tính bằng tay, từ một đối chứng, hoặc từ một giá trị đã công bố. Chương 6, Kiểm thử, biến việc này thành thói quen: các câu trả lời đã biết được đặt vào thư mục của chương trình, và một lệnh so sánh tất cả.
:::

::: answer exr:f6-01-a-ladder-of-dna
Trong một đoạn chữ của Go, kí hiệu `\` báo trước một kí hiệu đặc biệt chứ không đại diện cho chính nó. Muốn in một dấu, hãy gõ hai dấu: `\\`. Chẳng hạn:

```go file=examples/F6/c01solladder/main.go region=program
// A twisted DNA: the letters are pairs, the slashes two strands.
package main

import "fmt"

func main() {
    fmt.Println("A--T")
    fmt.Println(" \\/")
    fmt.Println(" /\\")
    fmt.Println("G--C")
    fmt.Println(" \\/")
    fmt.Println(" /\\")
    fmt.Println("T--A")
}
```

```text file=examples/F6/c01solladder/session.txt region=run
$ go run .
A--T
 \/
 /\
G--C
 \/
 /\
T--A
```
:::

::: hint exr:f6-01-a-ladder-of-dna
Go nói rằng một đoạn chữ giữa hai dấu ngoặc kép "thoát" (escape) khỏi nghĩa thường của nó ở kí hiệu `\`: kí hiệu đứng sau quyết định cái gì được in ra. Hãy tìm danh sách các cặp như thế trong bản đặc tả của Go, dưới đề mục "Rune literals". Một trong các cặp ấy in ra chính kí hiệu đó. Với câu hỏi cuối, hãy nhớ lại chữ cái nào đứng đối diện A và chữ cái nào đứng đối diện G.
:::

::: answer exr:f6-01-test-your-spreadsheet
Không có một câu trả lời duy nhất, vì các chương trình, phiên bản và ngôn ngữ khác nhau. Thường thì `SEPT1`, `MARCH1`, `DEC1` và `1-2` thành ngày tháng, `2310009E13` thành một số lớn, `007` thành 7, và không có gì cảnh báo bạn. Hãy ghi lại chương trình của bạn đã làm gì, kèm phiên bản của nó và ngày thử.
:::

::: hint exr:f6-01-test-your-spreadsheet
Sau khi gõ một cái tên, hãy sang ô khác rồi quay lại, và nhìn cả thứ hiện trong ô lẫn thứ hiện trên dòng để gõ. Thiết đặt của bước hai thường nằm trong một trình đơn về định dạng ô, dưới mục "text" (văn bản). Một quy tắc tốt cho một nhóm nêu ba điều: cột được thiết đặt thế nào trước khi dán, danh sách được sắp xếp và xem lại thế nào sau đó, và bản gốc còn nguyên được cất ở đâu.
:::

::: answer exr:f6-01-recipe-for-a-search
Một công thức: 1. Lấy tên tiếp theo. 2. Nó có bắt đầu bằng một hoặc hai chữ số rồi đến kí hiệu `-` không? Nếu không, sang dòng 5. 3. Ba chữ cái tiếp theo có phải là một trong các nhóm Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec, và tên có kết thúc ở đó không? Nếu không, sang dòng 5. 4. Ghi tên ấy vào danh sách ngày tháng. 5. Nếu còn tên, trở lại dòng 1. Với ví dụ này, nó bắt được `2-Sep` và `10-Mar`, và để bốn tên kia đi qua.
:::

::: hint exr:f6-01-recipe-for-a-search
Đừng viết "trông giống ngày tháng". Hãy nói kí hiệu nào đứng đầu, kí hiệu nào đến tiếp, và cái tên phải kết thúc ở đâu. Rồi thử công thức với những trường hợp khó: `H2-K1` và `MT-CO1` có kí hiệu `-` mà vẫn đúng. Hãy hỏi thêm công thức sẽ bỏ sót gì, chẳng hạn ngày viết theo thứ tự khác hoặc bằng ngôn ngữ khác, và những số có năm chữ số thay cho một ngày.
:::

::: answer exr:f6-01-mutation-and-typo
Một chú thích hoặc một dòng trống làm khác văn bản mà không làm khác kết quả. Một từ khác giữa hai dấu ngoặc kép làm khác kết quả. Một dấu ngoặc kép bị thiếu thì không để lại chương trình nào. Một gene có tín hiệu dừng sớm vẫn tạo ra một protein ngắn, hoặc tế bào phá huỷ bản chép, và tế bào sống tiếp hay không với kết quả ấy. Trình biên dịch thì không tạo ra gì cả và nói ra điều đó trước khi chạy.
:::

::: hint exr:f6-01-mutation-and-typo
Với thay đổi thứ nhất, hãy tìm những kí hiệu mà máy bỏ qua. Với câu hỏi cuối, hãy hỏi ai nhận ra thay đổi ấy, và vào lúc nào: trước khi có thứ gì được tạo ra, hay trong khi tế bào đang sống với nó.
:::
