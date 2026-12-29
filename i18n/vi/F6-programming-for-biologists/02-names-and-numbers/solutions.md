---
title: Lời giải
source: content/F6-programming-for-biologists/02-names-and-numbers/solutions.md
source_hash: "83649b7e"
translator: agent:f6-ch02
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-02-ready
1. Từ trên xuống dưới, hết dòng này đến dòng khác.
2. Số thứ tự của dòng, 7, và số thứ tự của kí tự trong dòng ấy, 2, nơi trình biên dịch dừng lại.
3. Không. Trình biên dịch kiểm tra chương trình có theo đúng luật của ngôn ngữ không. Còn câu trả lời có đúng không thì bạn phải đối chiếu với thế giới bên ngoài.
4. Không. Độ chênh \qty{10}{g} nhỏ hơn một vạch chia của cân, nên cân có thể chỉ cùng một số cho cả hai con chim.
5. Cộng ba số lại rồi chia tổng cho 3.
:::

## Tự kiểm

::: answer chk:f6-02-boxes-by-hand
Sau dòng thứ nhất, `eggs` chứa 2. Sau dòng thứ hai, `eggs` chứa 2 và `taken` chứa 1. Sau dòng thứ ba, `eggs` chứa 1 và `taken` vẫn chứa 1. Sau dòng thứ tư, `eggs` chứa 1 và `taken` chứa 0. Chương trình in `1 0`. Lần đổi cuối cùng của `taken` không mang quả trứng trở lại, vì phép trừ đã xảy ra trước đó.
:::

::: answer chk:f6-02-becomes
Dấu `=` không khẳng định hai vế bằng nhau: nó là một mệnh lệnh, bảo tính vế phải rồi đặt kết quả vào chiếc hộp ở vế trái.
:::

::: answer chk:f6-02-which-type
Số chân thì đếm: `int`. Chiều dài thì đo: `float64`. Ngày và nơi là văn bản: `string`. Còn sống hay không có hai câu trả lời: `bool`.
:::

::: answer chk:f6-02-mean-eggs
`eggs / nests` cho 1, vì 3 nằm gọn trong 5 một lần và phần dư 2 bị bỏ. Trên giấy, trung bình là 5 chia cho 3, khoảng 1,67 quả trứng trong một tổ. Dòng cần viết là `meanEggs := float64(eggs) / float64(nests)`.
:::

::: answer chk:f6-02-glue
Dòng thứ nhất in `3800150`, vì `+` dán hai đoạn văn bản. Dòng thứ hai in `3950`, vì `+` cộng hai số. Dấu ngoặc kép tạo ra khác biệt.
:::

::: answer chk:f6-02-find-the-tube
Trong danh sách, các chữ cái là chữ thường, mà với máy thì n và N là hai kí tự khác nhau. Cũng có thể có một dấu cách trước hoặc sau mã số. Hãy in mã ấy bằng `%q`: nó cho thấy các chữ đúng như chúng có, và cho thấy dấu cách nằm cạnh dấu ngoặc kép. `len` của mã là 4 nếu không có gì thừa.
:::

::: answer chk:f6-02-name-the-units
Một lựa chọn tốt: `distanceMillimetres`, `timeSeconds` và `speedMillimetresPerSecond`. Khi đó câu trả lời là 5, và con ốc sên đi được \qty{5}{mm} trong mỗi s. Nếu dùng m và h thì nó đi \qty{5}{m} trong mỗi h, điều mà một con ốc sên cũng làm được. Chỉ có các cái tên cho bạn biết người viết muốn nói cách nào.
:::

::: answer chk:f6-02-cancel
Số nhịp trong mỗi min nhân với số s thì không ra thứ gì có tên. Trước hết phải đổi thời gian ra min: `timeMinutes := timeSeconds / secondsPerMinute`, với `const secondsPerMinute = 60.0`. Rồi `heartBeats := beatsPerMinute * timeMinutes`, và min triệt tiêu.
:::

::: answer chk:f6-02-exact-numbers
0,5 và 0,25 và 17 là chính xác, và 0,75 cũng thế, vì nó là một nửa cộng một phần tư. 0,3 thì không: không tổng nào của một nửa, một phần tư, một phần tám và cứ thế tiếp tục chạm tới nó.
:::

::: answer chk:f6-02-tolerance
\qty{50}{g} là một lựa chọn hợp lí. Mỗi số đọc có thể lệch \qty{25}{g}, một số lệch lên và một số lệch xuống, nên hai lần cân cùng một con chim có thể khác nhau \qty{50}{g} mà con chim không hề thay đổi. Một dung sai nhỏ hơn sẽ báo một thay đổi do chiếc cân gây ra.
:::

::: answer chk:f6-02-hours
Trong \qty{1}{h} có 3 lần nhân đôi, nên trong \qty{21}{h} có 63 lần. Mười lần nhân đôi biến một tế bào thành 1024 tế bào, nên 1000 tế bào đã đi trước gần mười lần nhân đôi. Số đếm bị tràn ở lần nhân đôi thứ 54 chứ không phải lần thứ 63, sớm hơn chín lần nhân đôi, tức \qty{3}{h}.
:::

## Nhớ lại

::: answer chk:f6-02-recall
1. Nó kiểm tra mã nguồn theo luật của ngôn ngữ và dịch mã nguồn cho máy. Nó không tìm được một ý sai: một chương trình đúng luật mà tính sai thứ cần tính vẫn lọt qua.
2. Chúng nói tệp thuộc về gói nào, dùng bộ công cụ nào, và chương trình bắt đầu và kết thúc ở đâu. Máy cần chúng, và chúng giống nhau trong mọi chương trình nhỏ của ta.
3. Một lần cân thường nằm cách trung bình bao xa. Nó mô tả độ tản của các lần cân của riêng con chim này.
4. Trung bình của 100 chiếc lá. Sai số chuẩn giảm theo căn bậc hai của số lá, nên 100 chiếc lá cho một sai số nhỏ hơn khoảng $\sqrt{10}$, tức 3,2 lần.
5. Vì một lần sửa cũng có thể sai. Có dữ liệu gốc, bạn quay lại được để xem hôm ấy người ta đã ghi gì.
:::

## Bài tập

::: answer exr:f6-02-linked-boxes
`3 5`.
:::

::: solution exr:f6-02-linked-boxes
Sau dòng thứ nhất, `eggs` chứa 5. Dòng thứ hai tạo hộp `chicks` và chép số 5 vào đó. Dòng thứ ba đặt 3 vào `eggs` và không động tới thứ gì khác. Bản sao được làm một lần, đúng lúc dòng ấy chạy, và sau đó hai chiếc hộp không còn liên quan gì tới nhau.
:::

::: answer exr:f6-02-two-kinds-of-division
1. 3 và 1. 2. 0 và 2. 3. 4 và 2. 4. Bốn giá đầy, và còn thừa 2 ống cho giá thứ năm.
:::

::: solution exr:f6-02-two-kinds-of-division
Ở phần 2, số 7 không nằm gọn trong 2 lần nào, nên phần dư là cả số 2. Hãy kiểm tra từng cặp bằng cách đi ngược lại: 3 nhân 2 cộng 1 là 7, và 4 nhân 12 cộng 2 là 50.
:::

::: answer exr:f6-02-choose-type
1. `petals`, `int`. 2. `massGrams`, `float64`. 3. `scientificName`, `string`. 4. `sprouted`, `bool`. 5. `nestDegreesCelsius`, `float64`. 6. `meanEggs`, `float64`.
:::

::: solution exr:f6-02-choose-type
Thứ gì đếm thì vào `int`, thứ gì đo thì vào `float64`. Trung bình của các số đếm không phải là số đếm: 31 quả trứng trong 12 tổ cho khoảng 2,6 quả một tổ, và một `int` sẽ cắt nó còn 2.
:::

::: answer exr:f6-02-read-the-message
1. Ở dòng 7. 2. Số 3950 trong dấu ngoặc kép. Đáng lẽ nó phải đứng đó không có dấu ngoặc. 3. Chiếc hộp sẽ chứa văn bản, và `+` sẽ dán nó.
:::

::: solution exr:f6-02-read-the-message
Lỗi nằm ở kí tự thứ 14 của dòng, nơi có dấu ngoặc kép đầu tiên. Thông báo nói rằng một đoạn văn bản, `"3950"`, không vào được hộp `massGrams`, vì một chiếc hộp giữ kiểu của nó suốt đời, và hộp này là một `int`. Nếu không thế, về sau `massGrams + 150` có thể thành `3950150`. Vì vậy thật tốt khi máy dừng ngay ở dòng có lỗi.
:::

::: answer exr:f6-02-unit-names
1. Chẳng hạn `massGrams`, `flightSeconds`, `hourOfDay`, `wingBeatsPerSecond` và `distanceMetres`. 2. `t2` và `Time`, vì cả hai đều là thời gian.
:::

::: solution exr:f6-02-unit-names
Những cái tên khác cũng tốt nếu một người lạ đọc ra được giá trị ấy là gì và tính bằng đơn vị nào. Với `t2`, con ong bay \qty{600}{m} trong \qty{120}{s}, tức \qty{5}{m/s}. Với `Time`, chương trình chia 600 cho 14 và cho khoảng 43, mà trình biên dịch vẫn hài lòng.
:::

::: answer exr:f6-02-mean-flipper
1. \qty{187.33}{mm}. 2. 187, vì phần dư bị bỏ. 3. Sai số là \qty{0.33}{mm}, quá nhỏ đối với chiếc thước này.
:::

::: solution exr:f6-02-mean-flipper
Tổng là 562, và 3 nằm gọn trong đó 187 lần, dư 1. Với `sumMillimetres := 181 + 186 + 195`, dòng cần viết là `fmt.Printf("%.2f mm\n", float64(sumMillimetres)/3)`, và nó in `187.33 mm`. Số 3 không cần chuyển kiểu: một số đứng trong văn bản của chương trình nhận kiểu của thứ mà nó gặp. Ở đây sai số không gây hại. Nó sẽ gây hại cho hiệu giữa hai nhóm cách nhau \qty{0.5}{mm}.
:::

::: answer exr:f6-02-percent
1. Cách thứ nhất cho 0, cách thứ hai cho 85. 2. Cách thứ hai. Với 1 trên 3 hạt, nó cho 33 và mất phần 0,33 phía sau.
:::

::: solution exr:f6-02-percent
Người thứ nhất chia 17 cho 20 được 0, và 0 nhân 100 là 0. Người thứ hai nhân trước, và 1700 chia cho 20 là 85. Khi chạy, ta được `0` và `85`. Cách gọn gàng là chuyển kiểu, `100 * float64(sprouted) / float64(sown)`.
:::

::: answer exr:f6-02-plate
1. Hàng 5, cột 2. Mẫu 12 ở hàng 1, cột 12, và mẫu 13 ở hàng 2, cột 1. 2. Với mẫu 12. 3. Bớt đi 1 trước khi chia, và thêm 1 vào cuối.
:::

::: solution exr:f6-02-plate
Bốn hàng đầy chứa 48 mẫu, nên mẫu 49 và mẫu 50 mở đầu hàng 5. Dòng của phần 2 cho 2, 2 và 5 với các mẫu 12, 13 và 50, và số 2 của mẫu 12 là sai. Người ta đếm từ 1, còn phần dư của phép chia bắt đầu từ 0.

```go file=examples/F6/c02solplate/main.go region=program
func main() {
    const columns = 12
    sample := 50
    row := (sample-1)/columns + 1
    column := (sample-1)%columns + 1
    fmt.Println("row", row, "column", column)
}
```

```text file=examples/F6/c02solplate/session.txt region=run
$ go run .
row 5 column 2
```

Ai kiểm tra một chương trình cũng nên thử chỗ cuối của một hàng và chỗ đầu của hàng tiếp theo.
:::

::: answer exr:f6-02-fast-bee
1. Không. Con ong sẽ bay nhanh gần bằng âm thanh. 2. Số m trong mỗi min. 3. Nó in `5.0 m/s`.
:::

::: solution exr:f6-02-fast-bee
Con số 300 thì đúng, còn đơn vị đứng sau nó thì sai. Một con ong đi \qty{300}{m} trong \qty{1}{min} thì đi 300 chia cho 60, tức \qty{5}{m}, trong \qty{1}{s}.

```go file=examples/F6/c02solbee/main.go region=program
func main() {
    const secondsPerMinute = 60.0
    distanceMetres := 600.0
    timeMinutes := 2.0
    timeSeconds := timeMinutes * secondsPerMinute
    speedMetresPerSecond := distanceMetres / timeSeconds
    fmt.Printf("%.1f m/s\n", speedMetresPerSecond)
}
```

```text file=examples/F6/c02solbee/session.txt region=run
$ go run .
5.0 m/s
```

Đơn vị trong kết quả là văn bản do một người gõ vào. Hãy đối chiếu nó với các tên trong phép tính.
:::

::: answer exr:f6-02-read-the-table
1. `individualCode`, `string`; `flipperMillimetres`, `float64`; `massGrams`, `float64`; `sex`, `string`. 2. NA là văn bản, còn một `int` chỉ chứa số nguyên. Với số 0, trung bình sẽ là \qty{2700}{g}. 3. \qty{3600}{g}.
:::

::: solution exr:f6-02-read-the-table
Chiều dài cánh được đọc đến mm gần nhất, nên một `int` cũng chứa được. Tổng của ba khối lượng là 10800, và 10800 chia cho 3 là 3600. Nếu số 0 đứng thay cho con chim thứ tư, máy chia cho 4 và được 2700, nhỏ hơn mọi con chim đã cân. Một giá trị thiếu không phải là một giá trị nhỏ. Chương 7, Tệp và bảng, cho thấy một chương trình giữ hai thứ ấy tách nhau ra sao.
:::

::: answer exr:f6-02-exact-claim
Sai số khoảng $4 \times 10^{-17}$, nhỏ hơn nhiều so với sai số của một chiếc pipet. Người ấy có lí về `==`.
:::

::: solution exr:f6-02-exact-claim
Máy dựng các con số từ những phần một nửa, mà một phần mười không phải là một tổng như thế. Một chiếc pipet ở mức \qty{0.1}{mL}, chính xác đến \qty{0.001}{mL}, sai gấp hơn mười triệu triệu lần. Tổng tính bằng tay có sai số lớn hơn, vì người ta làm tròn và lỡ tay. Người ấy có lí ở một điểm: một chương trình hỏi tổng có *bằng* 0,3 không sẽ nhận câu trả lời là không. Thuốc chữa là một dung sai chứ không phải một cây bút chì.
:::

::: hint exr:f6-02-point-that-does-not-help
Hãy nhìn `sprouted`. Kiểu của nó đã cố định, còn một số không có hộp thì nhận kiểu của giá trị mà nó gặp. Số nguyên nào bằng `20.0`?
:::

::: answer exr:f6-02-point-that-does-not-help
1. Nó thành một `int`, tức số nguyên 20, nên 17 chia cho 20 bỏ phần dư và cho 0. 2. `share := float64(sprouted) / 20.0`, hoặc giữ nguyên dòng ấy và tạo chiếc hộp bằng `sprouted := 17.0`. Dòng `float64(sprouted) / float64(sown)` tốt hơn cả hai, vì số 20 có một cái tên. 3. Trình biên dịch từ chối, vì `0.5` không phải là số nguyên và không thể thành một `int` mà không bị cắt. Như thế tốt hơn: một thông báo làm bạn mất một chút thời gian, còn một số 0 im lặng có thể làm bạn mất cả một nghiên cứu.
:::

::: hint exr:f6-02-colony
Nhân cả hai vế với 4, chia cho $\pi$, rồi lấy căn bậc hai. Về cái tên, hãy viết từ "Square" trước đơn vị.
:::

::: answer exr:f6-02-colony
$d = \sqrt{4A/\pi}$, và với \qty{12.6}{mm^2} thì đó là $\sqrt{16.04}$, khoảng \qty{4.0}{mm}. Trong một chương trình, `areaSquareMillimetres := 12.6` giữ diện tích, và dòng quyết định là `diameterMillimetres := math.Sqrt(4 * areaSquareMillimetres / math.Pi)`. Với `%.1f mm`, nó in `4.0 mm`.

Đặt trở lại vào công thức: $\pi \times 4.0^2 / 4$ là \qty{12.57}{mm^2}, làm tròn thành 12,6. Nếu bạn lỡ tay khi rút $d$ ra thì chỗ sai sẽ lộ ở đây.
:::

::: hint exr:f6-02-order-of-adding
Máy tính từ trái sang phải và giữ 15 hoặc 16 chữ số. Sau bước đầu tiên, nó đang giữ gì?
:::

::: answer exr:f6-02-order-of-adding
Dòng thứ nhất in `0`, dòng thứ hai in `1e-12`. Ở dòng thứ nhất, cá voi và vi khuẩn được cộng lại, vi khuẩn rơi khỏi đuôi của dãy chữ số, rồi cá voi bị trừ đi chính nó. Ở dòng thứ hai, cá voi đã đi mất trước khi vi khuẩn tới. Trên giấy, bạn được đổi thứ tự của một tổng tuỳ ý, còn với số dấu phẩy động thì không. Vì vậy hãy cộng từ nhỏ đến lớn: mười triệu sinh vật phù du trước, rồi 40 con cá, rồi con cá voi. Các thứ nhỏ dồn lại thành một tổng đủ lớn để tồn tại bên cạnh con cá voi.
:::

::: hint exr:f6-02-mean-of-pictures
200 cộng 100 phải vượt qua mép của vòng tròn trước khi có phép chia nào. Hoặc cho nó một vòng lớn hơn, hoặc làm cho các số nhỏ đi trước.
:::

::: answer exr:f6-02-mean-of-pictures
1. Tổng trong một `byte` là 44, và một nửa của nó là 22. 2. `(int(first) + int(second)) / 2` cộng trong một hộp lớn hơn, còn `first/2 + second/2` chia đôi trước khi cộng. Cả hai cho 150. 3. Với 201 và 101, cách thứ nhất cho 151, còn cách thứ hai cho 100 + 50 = 150, vì mỗi nửa đánh rơi phần dư 1. Cách thứ nhất đúng, nên hãy dùng nó. Cách thứ hai lệch nhiều nhất một mức xám.
:::
