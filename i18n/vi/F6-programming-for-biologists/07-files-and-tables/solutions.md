---
title: Lời giải
source: content/F6-programming-for-biologists/07-files-and-tables/solutions.md
source_hash: "d87f4f77"
translator: agent:f6-ch07
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-07-ready
1. Lỗi. Khi lỗi khác `nil`, giá trị đứng cạnh nó không phải là câu trả lời.
2. Giá trị không của loại giá trị mà *map* giữ: 0 với số và văn bản trống với văn bản. Dạng `v, ok := m[k]` cho bạn biết rằng cái tên không có ở đó.
3. Trung bình là 3 500 g. Với giá trị thứ tư bằng 0, nó là 10 500 / 4 = 2 625 g.
4. Một số thành viên của quần thể có nhiều cơ hội lọt vào mẫu hơn những thành viên khác, nên mẫu có xu hướng lệch khỏi sự thật về một phía.
:::

## Tự kiểm tra

::: answer chk:f6-07-lines-and-rows
Các dòng bắt đầu bằng `2:` và `3:` biến mất. Dòng cuối vẫn là `345 lines`, vì số đếm không phụ thuộc vào `show`.
:::

::: answer chk:f6-07-which-column
Mảnh số 13. Nó cho đúng số trung bình với tệp này. Nhưng nó sai với mọi hàng mà ở đó giai đoạn không có dấu phẩy, và dòng tiêu đề thì đặt khối lượng ở chỗ 12.
:::

::: answer chk:f6-07-tidy-or-not
Không. Loại chim là một biến, và ở đây các giá trị của nó đứng trong dòng tiêu đề. Bảng dài có các cột `site`, `species` và `count` (địa điểm, loài, số đếm), và ba hàng cho mỗi địa điểm.
:::

::: answer chk:f6-07-empty-text
Dòng đó là `0 strconv.ParseFloat: parsing "": invalid syntax`. Trung bình thứ nhất thành 10 800 / 5 = 2 160 g, còn trung bình thứ hai vẫn là 3 600 g, vì vẫn có ba con chim được đo như trước.
:::

::: answer chk:f6-07-one-bad-row
Một con chim cánh cụt chưa đầy đủ, và lỗi `flipper length is "NA"`. Hàm ra về ở ô đầu tiên không dùng được và không hề nhìn đến khối lượng. Với hàng thứ hai, lỗi là `species is "Gentoo"`, vì văn bản ngắn này không phải là một trong ba cách viết trong *map*.
:::

::: answer chk:f6-07-one-line
`sum[bird.species] += bird.mass` thành `sum[bird.species] += bird.flipper`. Các con số bây giờ là chiều dài tính bằng mm, gần với 195 mm của con chim trong hình mở đầu. Lần chạy cho 190,0, 195,8 và 217,2.
:::

## Nhớ lại

::: answer chk:f6-07-recall
1. Nó tìm ra những chỗ vi phạm quy tắc của ngôn ngữ, như thiếu một dấu ngoặc kép. Nó không tìm ra được một câu sai sự thật hay một công thức sai.
2. 0, 1, 2 và 3: bốn giá trị.
3. Không đáng gì. Hãy nhìn vào lỗi và đừng dùng con số.
4. Số 4. Chương trình dừng lại với một thông báo về chỉ số nằm ngoài khoảng.
5. Giá trị mà hàm cho trong một trường hợp bạn đã tính tay, với giá trị tính tay ấy.
6. Các điểm của nhóm có độ lệch chuẩn lớn hơn nằm xa số trung bình chung hơn.
7. Cái cây, nếu cái cây là thứ đã nhận nghiệm thức. Bốn chiếc lá là bốn lần nhìn vào một đơn vị.
:::

## Các bài tập

::: answer exr:f6-07-count-the-cells
1. Ba ô, bốn mảnh. 2. Bốn ô, bốn mảnh, và ô cuối để trống. 3. Ba ô, năm mảnh.
:::

::: solution exr:f6-07-count-the-cells
Nhát cắt cho số mảnh nhiều hơn số dấu phẩy một đơn vị. Bộ đọc chỉ đếm các dấu phẩy nằm ngoài dấu ngoặc kép: 2, 3 và 2. Ở dòng 2, sau dấu phẩy cuối không có gì, và đó là một ô chứa văn bản trống.
:::

::: answer exr:f6-07-zero-or-hole
1. `0`. 2. `NA`. 3. `NA`. 4. `0`. 5. `NA`.
:::

::: solution exr:f6-07-zero-or-hole
Ở câu 1 và câu 4, có người đã nhìn và không thấy gì. Ở câu 2 và câu 5, có thể đã có trứng hoặc bướm đêm, và không ai biết là bao nhiêu. Câu thứ ba cần lời giải thích. Cây không có chiều cao vào ngày 9 vì nó đã chết, và đó là một kết quả. Hãy viết NA cho chiều cao và thêm một cột `alive` (còn sống) với có hoặc không, nếu không thì chiều cao trung bình của một nghiệm thức kém sẽ trông quá đẹp.
:::

::: answer exr:f6-07-the-word-nan
```text file=examples/F6/c07nan/session.txt region=run
$ go run . | tail -2
NaN <nil>
NaN NaN
```
:::

::: solution exr:f6-07-the-word-nan
Lỗi là `<nil>`, nên chương trình coi ô ấy là một con chim đã được đo và cộng nó vào tổng. Từ lúc đó tổng là NaN, và cả hai số trung bình cũng vậy. Một quy tắc về độ lớn bắt được nó, như quy tắc 5 của bài thực hành: `NaN` không nằm giữa giới hạn nào cả.
:::

::: answer exr:f6-07-close-the-account
Tìm hàng bị mất. Bảng có 1 200 hàng, mà 1 164 + 35 = 1 199.
:::

::: solution exr:f6-07-close-the-account
Mỗi hàng phải được giữ hoặc được ghi chú. Có một hàng không thuộc bên nào, nên ở đâu đó chương trình đã bỏ một hàng mà không ghi lại, chẳng hạn bằng một `continue` không kèm ghi chú. Đừng dùng kết quả trước khi bạn biết đó là hàng nào.
:::

::: answer exr:f6-07-size-of-a-table
Khoảng 154 chữ cái trong một dòng, và khoảng 154 MB cho một triệu hàng.
:::

::: solution exr:f6-07-size-of-a-table
53 098 / 345 = 153,9 chữ cái, kể cả kí hiệu hết dòng. Một triệu dòng chứa khoảng 154 triệu chữ cái, mỗi chữ cái chiếm một byte, nên tệp có khoảng 154 MB.
:::

::: answer exr:f6-07-make-it-tidy
`pond,species,time,count`, với 2 × 2 × 2 = 8 hàng.
:::

::: solution exr:f6-07-make-it-tidy
Dòng tiêu đề cũ giữ hai biến trong mỗi cái tên: loại chim và buổi. Các hàng của ao phía bắc là `North,ducks,m,12`, `North,ducks,e,7`, `North,coots,m,3` và `North,coots,e,5`. Ao phía nam có bốn hàng cùng dạng, với các số đếm 0, 4, NA và 2. Số 0 và NA vẫn giữ nguyên như cũ.
:::

::: answer exr:f6-07-zero-by-species
3 676,3 g ở chim Adélie và 5 035,1 g ở chim Gentoo.
:::

::: solution exr:f6-07-zero-by-species
Tổng các khối lượng không đổi, và nó được chia cho thêm một con chim. Adélie: 3 700,66 × 151 / 152 = 3 676,31 g. Gentoo: 5 076,02 × 123 / 124 = 5 035,08 g. Chim Gentoo mất nhiều hơn vì trung bình của chúng lớn hơn và nhóm của chúng nhỏ hơn.
:::

::: answer exr:f6-07-mean-of-means
1. 4 169,9 g. 2. Mỗi số trung bình phải được tính đúng bằng số con chim của nó: 4 201,8 g.
:::

::: solution exr:f6-07-mean-of-means
(3 700,7 + 3 733,1 + 5 076,0) / 3 = 4 169,9 g. Trong tổng này một con quai mũ nặng kí hơn hai con Adélie, vì 68 con chim có tiếng nói ngang với 151 con. Hãy biến mỗi số trung bình trở lại thành một tổng: 3 700,7 × 151 = 558 805,7 g, 3 733,1 × 68 = 253 850,8 g và 5 076,0 × 123 = 624 348,0 g. Cộng lại là 1 437 004,5 g, và chia cho 342 con chim thì được 4 201,8 g.
:::

::: answer exr:f6-07-the-empty-copy
`os.Create`. Đúng ra phải là `os.Open`.
:::

::: solution exr:f6-07-the-empty-copy
`os.Create` xoá sạch nội dung của tệp đã có ở đó. Sau đó bộ đọc gặp một tệp trống, tức là một bảng có 0 hàng, không có lỗi nào. Bạn học sinh đã sao chép trước, nên không mất gì. Hãy giữ tệp gốc ở nơi mà các chương trình của bạn không ghi vào.
:::

::: answer exr:f6-07-faults-that-pass
1. Nó bắt được dòng 4 và dòng 6. Các dòng 3, 5, 7 và 9 đi lọt. 2. Bảng không có con chim quai mũ nào, và một *map* cho 0 với cái tên mà nó không có. 3. Con chim sinh đôi ở dòng 9.
:::

::: solution exr:f6-07-faults-that-pass
Những lỗi đi lọt đều là số. Thừa một số không là đủ kéo trung bình của chim Adélie lên 20 625 g, và điều này lộ ra ngay. Từ `NaN` làm cả trung bình của chim Gentoo thành `NaN`, và nó che mất số -999 đứng cạnh. Quy tắc 5 cần những giới hạn rộng, không lấy từ chính bảng đó, chẳng hạn từ 1 000 đến 10 000 g:

```go file=examples/F6/c07sol2/read.go region=check
if !(bird.flipper >= 100 && bird.flipper <= 300) {
    return bird, fmt.Errorf("flipper of %v mm", bird.flipper)
}
if !(bird.mass >= 1000 && bird.mass <= 10000) {
    return bird, fmt.Errorf("mass of %v g", bird.mass)
}
```

Dấu `!` lật ngược phép so sánh: bỏ con chim ra nếu câu "khối lượng của nó nằm giữa hai giới hạn" không đúng. Cách này bắt được cả `NaN`, vì mọi phép so sánh với `NaN` đều sai. Giờ đây các dòng 2, 8 và 9 ở lại, và bảng gốc vẫn cho 342 con được giữ, 2 con bị bỏ ra. Dòng 9 là con chim ở dòng 8 bị gõ hai lần, hay là một con khác cùng cỡ? Không quy tắc nào về các con số trả lời được. Bảng cần một cột gọi tên con chim.
:::

::: answer exr:f6-07-species-and-sex
1. Một văn bản ghép từ loài và giới tính, như `"Adelie MALE"`. 2. 333 con chim. 3. Ở chim cánh cụt quai mũ.
:::

::: solution exr:f6-07-species-and-sex
Một *map* nhận một cái tên cho mỗi giá trị, và một văn bản ghép bằng `+` là một cái tên: `species + " " + sex`. Các số đếm cộng lại là 73 + 73 + 34 + 34 + 58 + 61 = 333. Trong 11 con chim còn lại, 9 con có khối lượng mà không có giới tính, và 2 con không có cả hai. Con đực nặng hơn 4 043,5 - 3 368,8 = 674,7 g ở chim Adélie, 411,8 g ở chim quai mũ và 805,1 g ở chim Gentoo.
:::

::: answer exr:f6-07-sorting-dates
1. `1/12/2009`, `16/11/2007`, `9/11/2007`: các ngày sai thứ tự. 2. Phần lớn nhất đứng trước và mỗi phần có độ rộng cố định.
:::

::: solution exr:f6-07-sorting-dates
Dấu `/` đứng trước các chữ số trong bảng kí hiệu, nên `1/` đứng trước `16`, và `16` đứng trước `9`. Kết quả là 2009, 2007, 2007. Khi năm đứng trước, phép so sánh từ bên trái so năm, rồi tháng, rồi ngày. Hai chữ số giữ mỗi phần ở đúng chỗ: không có chúng, `2007-9-1` sẽ đứng sau `2007-11-1`. RFC 3339 ghi lại dạng này [@rfc3339].
:::

::: answer exr:f6-07-large-sample
Lời khẳng định sai. Cỡ của phần còn lại không quan trọng, lí do của các lỗ hổng mới quan trọng.
:::

::: solution exr:f6-07-large-sample
Nếu một sợi cáp bị lỏng ở một khay được chọn ngẫu nhiên, 60 cây ấy cũng giống những cây khác, và trung bình của 340 cây là trung thực. Nếu cảm biến không thấy gì dưới 5 mm, 60 cây ấy là những cây con nhỏ nhất, và trung bình của phần còn lại quá cao. Báo cáo phải nói vì sao mất các số đọc.
:::

::: answer exr:f6-07-count-the-holes
Cột `Comments`, với 290 lỗ hổng. Đó không phải là lỗi: không có gì cần ghi.
:::

::: hint exr:f6-07-count-the-holes
Hãy làm một *slice* số nguyên có một chỗ cho mỗi cột: `make([]int, len(rows[0]))`. Một vòng lặp nằm trong một vòng lặp đi qua mọi ô, và số `i` của ô cũng là chỗ trong *slice* của bạn. Một chương trình như vậy là `c07sol4` trong các tệp của bộ sách này.
:::

::: answer exr:f6-07-your-own-table
Tuỳ bảng của bạn. Số hàng được giữ và số ghi chú phải cộng lại bằng 20 hàng mà bạn đã viết.
:::

::: hint exr:f6-07-your-own-table
Trước hết hãy hỏi một quan sát là gì: một chiếc lá vào một ngày, một lần đọc của một nhiệt kế, một lần nhìn ra máng ăn. Đó là hàng của bạn. Hãy viết đơn vị vào tên của cột. README nói ai đã đo, đo bằng gì, chính xác đến đâu, và NA thay cho điều gì.
:::
