---
title: Bài tập
source: content/F6-programming-for-biologists/03-choices-and-loops/exercises.md
source_hash: "f28d76a9"
translator: agent:f6-ch03
reviewed_by: ""
---

Hãy cầm bút chì trước khi đặt tay lên bàn phím. Hãy nói trước chương trình sẽ in gì, rồi mới chạy nó. Mọi khối lượng hạt đậu và mọi chậu cây ở đây đều là bịa ra.

::: exercise exr:f6-03-water-the-pots {level=1 kind=computation}
Năm chậu có đất khô ở mức khác nhau. Hãy viết ra năm dòng mà vòng lặp này in. Khi in, `gets much water` là được tưới nhiều, `gets some water` là được tưới một ít, và `waits` là chờ.

```go file=examples/F6/c03water/main.go region=loop
for pot := range 5 {
    drySoilPercent := 20 * pot
    if drySoilPercent > 60 {
        fmt.Println("pot", pot, "gets much water")
    } else if drySoilPercent >= 40 {
        fmt.Println("pot", pot, "gets some water")
    } else {
        fmt.Println("pot", pot, "waits")
    }
}
```

1. Điền vào một bảng với các cột `pot`, `drySoilPercent` và những chữ được in ra.
2. Chậu nào thay đổi nếu bạn viết `>= 60` thay cho `> 60`?
:::

::: exercise exr:f6-03-zero-percent {level=1 kind=context}
Một đồng nghiệp đếm G và C trong 48 chữ cái đầu của phage lambda. Làm bằng tay, họ tìm được 24. Chương trình kết thúc bằng dòng này:

`fmt.Println(gc/len(dna)*100, "percent of the letters are G or C")`

Nó in `0 percent of the letters are G or C`.

1. Làm sao bạn thấy từ kết quả in ra rằng có gì đó sai, trước khi nhìn vào chương trình?
2. Máy làm hai phép tính theo thứ tự nào, và phép tính đầu cho kết quả gì?
3. Hãy sửa dòng đó.
:::

::: exercise exr:f6-03-read-the-message {level=1 kind=data}
Một chương trình phải in "a whole bean" (một hạt lành) khi ô `holes` chứa 0. Một dòng của nó là `if holes = 0 {`. Trình biên dịch trả lời:

```text file=examples/F6/c03seed/session.txt region=equal-run
$ go run main.go
# command-line-arguments
./main.go:8:11: syntax error: cannot use assignment holes = 0 as value
```

1. Bạn nên nhìn vào dòng nào, và vào kí tự thứ mấy của dòng đó?
2. Người viết có ý gì, và họ đã viết gì?
3. Chương trình có chạy chút nào không?
:::

::: exercise exr:f6-03-count-the-rounds {level=1 kind=computation}
Một chương trình có bốn vòng lặp này, cái nọ sau cái kia. Trong mỗi vòng của mỗi vòng lặp, nó cộng 1 vào ô `rounds`.

- Vòng lặp A: `for i := 0; i < 6; i++`
- Vòng lặp B: `for i := 1; i <= 6; i++`
- Vòng lặp C: `for i := 6; i < 6; i++`
- Vòng lặp D: `for i := 0; i < 6; i += 2`

1. Mỗi vòng lặp chạy bao nhiêu vòng?
2. Dòng cuối in ra số trong `rounds`. Đó là số nào?
:::

::: exercise exr:f6-03-exactly-at-the-limit {level=1 kind=data}
Hai sinh viên dùng ngăn kéo 10 000 hạt đậu bịa ra và giới hạn 350 mg. Một người đếm được 4 983 hạt nặng, người kia 5 016. Cả hai chương trình đều chạy mà không có thông báo.

1. Hai chương trình khác nhau ở một dấu. Dấu nào?
2. Có bao nhiêu hạt có khối lượng đúng bằng 350 mg?
3. Hãy viết một câu cho báo cáo mà không để lại chỗ ngờ nào về những hạt này.
:::

::: exercise exr:f6-03-middle-size {level=2 kind=computation compute=true}
Để so sánh hai loại đất cho công bằng, bạn cần những hạt cỡ vừa, từ 300 đến 400 mg, kể cả hai đầu.

1. Trong 301 khối lượng có thể có, bao nhiêu giá trị nằm trong khoảng này? Hãy ước lượng số hạt như thế trong 10 000 hạt.
2. Sửa chương trình của ngăn kéo để nó đếm những hạt này.
3. Một người bạn viết `||` thay cho `&&`. Chương trình của họ đếm cái gì?
:::

::: exercise exr:f6-03-to-a-billion {level=2 kind=estimation compute=true}
Một vi khuẩn phân chia, hai con của nó phân chia, và cứ thế. Giả sử mỗi lần nhân đôi mất 20 phút và không thứ gì cạn đi.

1. Viết một vòng lặp nhân đôi ô `cells` cho tới khi nó chứa ít nhất 1 000 000 000, và đếm số lần nhân đôi.
2. Trước đó hãy ước lượng câu trả lời bằng tay. Dùng điều này: mười lần nhân đôi cho 1 024, tức khoảng 1 000.
3. Sau bao nhiêu giờ thì tới đó? Vì sao không đĩa nuôi nào trong phòng thí nghiệm cứ tiếp tục như thế?
:::

::: exercise exr:f6-03-a-colleagues-loop {level=2 kind=context}
Một đồng nghiệp đang đi nghỉ và để lại cho bạn vòng lặp này, không kèm lời chú thích nào. Ô `dna` chứa 48 chữ cái của phage lambda ở @sec:a-walk-along-dna, và dòng cuối của chương trình in `best`.

```go file=examples/F6/c03stretch/main.go region=loop
here, best := 1, 1
for i := 1; i < len(dna); i++ {
    if dna[i] == dna[i-1] {
        here++
    } else {
        here = 1
    }
    if here > best {
        best = here
    }
}
```

1. Hãy theo tám chữ cái đầu bằng tay. Viết `here` và `best` sau mỗi vòng.
2. Vòng lặp này tìm cái gì? Hãy đặt cho hai ô những cái tên hay hơn.
3. Ở đây chuyến đi bắt đầu bằng `i := 1`. Đó có phải là lỗi không?
4. Nó in gì cho 48 chữ cái?
:::

::: exercise exr:f6-03-lightest-bean {level=2 kind=context compute=true}
Vòng lặp này đi tìm hạt nhẹ nhất của ngăn kéo.

```go file=examples/F6/c03falsesmallest/main.go region=loop
smallestMilligrams := 0
for seed := range 10000 {
    massMilligrams := 200 + seed*93%301
    if massMilligrams < smallestMilligrams {
        smallestMilligrams = massMilligrams
    }
}
```

Chương trình kết thúc bằng dòng `the lightest bean has 0 mg`, tức là hạt nhẹ nhất nặng 0 mg.

1. Vì sao câu trả lời này không thể đúng?
2. Hãy theo ba vòng đầu. Vì sao ô không bao giờ thay đổi?
3. Hãy sửa vòng lặp bằng cách đổi một con số, và nói bạn chờ đợi câu trả lời nào.
:::

::: exercise exr:f6-03-beans-in-a-bed {level=2 kind=computation compute=true}
Một luống dài 200 cm. Cứ 25 cm bạn gieo một hạt, và ở mỗi đầu luống có một hạt.

1. Có bao nhiêu khoảng cách và bao nhiêu hạt?
2. Viết một vòng lặp có ô `place` đi dọc luống theo các bước 25, và đếm số hạt.
3. Nó đếm được bao nhiêu hạt với `<` thay cho `<=`, và hạt nào bị thiếu?
:::

::: exercise exr:f6-03-boxes-of-a-tray {level=2 kind=computation}
Hãy làm vòng lặp của cái khay bằng bút chì. Các hạt từ 0 đến 6 nặng 200, 293, 386, 479, 271, 364 và 457 mg. Hạt 4 có lỗ. Một hạt được gieo nếu nó lành và nặng hơn 350 mg. Khay này đầy khi có 3 hạt.

1. Lập một bảng với một dòng cho mỗi vòng và các cột `seed`, `pickedUp`, `sown` và "continue hay break?".
2. Cuối cùng `pickedUp` và `sown` chứa gì?
3. Hạt nào không bao giờ được nhặt lên?
:::

::: exercise exr:f6-03-mendel-by-a-rule {level=2 kind=data compute=true}
Mendel đếm được 5 474 hạt trơn và 1 850 hạt nhăn, tổng cộng 7 324 [@mendel1866]. Hãy viết một vòng lặp qua 7 324 hạt đậu bịa ra, trong đó cứ bốn hạt có một hạt nhăn và các hạt còn lại đều trơn.

1. Chương trình của bạn đếm được bao nhiêu hạt trơn và hạt nhăn?
2. So với các con số của Mendel, chúng cách nhau bao xa?
3. Một người bạn nói: "Chương trình cho gần đúng các con số của Mendel, nên nó cho thấy sự di truyền hoạt động thế nào." Bạn trả lời ra sao?
:::

::: exercise exr:f6-03-same-for-all {level=2 kind=context}
Trong một báo cáo bạn đọc thấy: "Các hạt được một chương trình máy tính phân loại, và nó xử lí mỗi hạt theo đúng một cách như nhau. Vì vậy kết quả không có sai sót."

1. Phần nào của khẳng định này là đúng?
2. Hãy nêu hai lỗi trong chương này mà một chương trình như thế có thể mắc, và không đưa ra thông báo nào.
3. Bạn sẽ yêu cầu các tác giả thêm gì vào báo cáo?
:::

::: exercise exr:f6-03-find-a-word {level=3 kind=data compute=true}
Trong DNA, ba chữ cái ATG thường đứng ở chỗ thông điệp cho một protein bắt đầu. Hãy viết một chương trình đi dọc 48 chữ cái đầu của phage lambda và in ra chỗ từ ATG bắt đầu, đếm theo cách của nhà sinh học.

1. Một từ ba chữ cái cần `dna[i]`, `dna[i+1]` và `dna[i+2]`. Giá trị `i` lớn nhất được phép là bao nhiêu?
2. Viết vòng lặp cùng điều kiện của nó, rồi chạy.
3. Kiểm tra chương trình với các văn bản `ATGCCC` và `CCCATG`. Vì sao lại là hai văn bản này?
4. Tìm thấy một chỗ như thế có chứng tỏ một gene bắt đầu ở đó không?
:::

::: exercise exr:f6-03-map-of-the-tray {level=3 kind=data compute=true}
Một khay có 8 hàng, mỗi hàng 12 chỗ. Các hạt từ 0 đến 95 của ngăn kéo nằm trong khay, hết hàng này đến hàng khác. Hãy in một bản đồ với dấu `#` cho hạt nặng hơn 350 mg và `.` cho hạt nhẹ hơn, và số hạt nặng ở phía dưới.

1. Một vòng lặp có thể nằm trong một vòng lặp khác. Vòng lặp nào đi qua các hàng, và dòng ở trong cùng chạy tất cả bao nhiêu lần?
2. Viết số thứ tự của hạt bằng `row` và `column`.
3. Ước lượng số hạt nặng, rồi chạy chương trình.
4. Hãy nhìn bản đồ. Hoạ tiết có giống ngẫu nhiên không? Nó cho bạn biết gì về quy tắc đã tạo ra các khối lượng?
:::
