---
title: Một độ dốc hay ba
source: content/F6-programming-for-biologists/15-reading-r/04-one-slope-or-three.md
source_hash: "1c17a22a"
translator: agent:f6-ch15
reviewed_by: ""
---

Hãy đặt hai con chim cạnh nhau, một con chim cánh cụt quai mũ và một con Gentoo, mỗi con có cánh chèo dài 205 mm. Đường thẳng của mục trước có một câu trả lời chung cho cả hai, vì nó không nhìn thấy loài: khoảng 4 405 g. Bạn có chờ đợi hai con nặng như nhau không? Gentoo là loài nặng hơn. Nếu bạn ngờ như thế, bạn có thêm hai câu hỏi, và R có một dấu cho mỗi câu.

## Dấu cộng: ba đường song song

Câu hỏi thứ nhất: với cùng chiều dài cánh chèo, có loài nào nặng hơn loài khác không? Hãy thêm loài vào bên phải.

```r file=examples/F6/c15birds/shifted.R.txt region=shifted
shifted <- lm(mass ~ flipper + species, data = birds)
round(coef(shifted), 1)
```

```text file=examples/F6/c15birds/session.txt region=shifted
$ Rscript shifted.R
     (Intercept)          flipper speciesChinstrap    speciesGentoo
         -4031.5             40.7           -206.5            266.8
```

Dấu cộng không cộng một số với một chữ. Hãy đọc nó là "và": khối lượng được mô hình hoá theo cánh chèo và loài. Kết quả là ba đường thẳng có chung một độ dốc 40,7 g cho 1 mm, mỗi đường được dời lên hoặc xuống một lượng riêng.

Nhưng ba đường ấy ở đâu? Kết quả nêu tên Chinstrap và Gentoo, còn Adélie thì vắng mặt. R đã lấy loài này làm *nhóm gốc*, vì tên của nó đứng đầu theo thứ tự chữ cái. Hai hàng kia là chênh lệch so với nhóm gốc:

| Loài | Điểm đầu của đường | g ở 205 mm |
| --- | --- | --- |
| Adelie | -4031,5 | 4 312 |
| Chinstrap | -4031,5 - 206,5 = -4238,0 | 4 105,5 |
| Gentoo | -4031,5 + 266,8 = -3764,7 | 4 578,8 |

Vậy theo mô hình này, với cùng chiều dài cánh chèo, một con Gentoo nặng hơn một con quai mũ khoảng 473 g.

## Dấu sao: ba độ dốc

Câu hỏi thứ hai đi xa hơn: khối lượng có tăng theo cánh chèo nhanh như nhau ở mỗi loài không? Muốn biết, các đường phải được tự do có độ dốc khác nhau. Đây là dòng lệnh ở trang mở đầu, được vẽ ở bên phải của @fig:f6-15-one-or-three. Nó nói: *khối lượng được mô hình hoá theo chiều dài cánh chèo, với một tung độ gốc và một độ dốc cho mỗi loài*.

```r file=examples/F6/c15birds/three.R.txt region=three
three <- lm(mass ~ flipper * species, data = birds)
round(cbind(estimate = coef(three), confint(three)), 1)
```

```text file=examples/F6/c15birds/session.txt region=three
$ Rscript three.R
                         estimate   2.5 %  97.5 %
(Intercept)               -2535.8 -4265.8  -805.9
flipper                      32.8    23.7    41.9
speciesChinstrap           -501.4 -3498.1  2495.4
speciesGentoo             -4251.4 -7059.1 -1443.8
flipper:speciesChinstrap      1.7   -13.7    17.2
flipper:speciesGentoo        21.8     8.1    35.4
```

Dấu sao không nhân. `flipper * species` là cách viết gọn của `flipper + species + flipper:species` [@rformula2026]. Phần có dấu hai chấm là phần mới. Nó cho phép độ dốc phụ thuộc vào loài. Hàm `cbind` đặt các cột cạnh nhau, và `confint` cho hai đầu của [[confidence-interval|khoảng tin cậy]] 95 phần trăm của mỗi hàng.

::: figure fig:f6-15-one-or-three {fig=f6-15-one-or-three width=1 alt="Hai biểu đồ của cùng 342 con chim cánh cụt, chiều dài cánh chèo từ 170 đến 230 mm theo chiều ngang và khối lượng cơ thể từ 3 000 đến 6 000 g theo chiều lên. Trái, một đường đậm qua mọi điểm, 49,7 g cho 1 mm. Phải, ba đường, mỗi đường chỉ dài bằng khoảng của loài mình: Adélie 32,8, quai mũ 34,6 và Gentoo 54,6 g cho 1 mm. Đường của Gentoo dốc nhất."}
Một dấu sao trong công thức làm nên sự khác nhau giữa hai hình này. Các con số ở bên phải là độ dốc tính bằng g cho 1 mm.
:::

## Đọc bảng từng hàng một

Sáu hàng, mỗi loài hai hàng. Quy tắc vẫn như trước: những hàng trơn là nhóm gốc, và mỗi hàng có một cái tên bên trong là chênh lệch so với nhóm gốc.

- `flipper`, 32,8: độ dốc *của Adélie*. Nó không phải là độ dốc cho mọi con chim.
- `flipper:speciesChinstrap`, 1,7: đường của loài quai mũ dốc hơn bao nhiêu. Độ dốc của nó là 32,8 + 1,7, khoảng 34,5 g cho 1 mm.
- `flipper:speciesGentoo`, 21,8: cũng thế cho Gentoo. Độ dốc của nó là 32,8 + 21,8 = 54,6 g cho 1 mm.

@fig:f6-15-reading-rows vẽ điều này cho những con chim có cánh chèo hơn kém nhau 10 mm.

::: figure fig:f6-15-reading-rows {fig=f6-15-reading-rows width=1 alt="Ba thanh cho thấy một con chim nặng hơn bao nhiêu, tính trung bình, khi cánh chèo của nó dài hơn 10 mm. Thanh nào cũng bắt đầu bằng cùng một đoạn xám 328 g, hàng flipper của bảng. Thanh của Adélie dừng ở đó. Thanh của loài quai mũ thêm 17 g, tất cả là 346 g. Thanh của Gentoo thêm 218 g, tất cả là 546 g."}
Một hàng có dấu hai chấm là một đoạn được cộng vào nhóm gốc. Không hàng nào của bảng chứa độ dốc của chim Gentoo: bạn phải tự cộng. Các tổng dùng nhiều chữ số hơn.
:::

Bạn có thể tin cách đọc này không? Hãy thử nó. Lấy riêng các con Gentoo ra khỏi bảng và khớp một đường qua chúng, không có con chim nào khác:

```r file=examples/F6/c15birds/gentoo.R.txt region=gentoo
gentoo <- filter(birds, species == "Gentoo")
round(coef(lm(mass ~ flipper, data = gentoo)), 1)
```

```text file=examples/F6/c15birds/session.txt region=gentoo
$ Rscript gentoo.R
(Intercept)     flipper
    -6787.3        54.6
```

Độ dốc lại là 54,6. Điểm đầu cũng khớp, sai khác chỉ do làm tròn: -2535,8 - 4251,4 = -6787,2.

Giờ đến hai cột bên phải. Với Gentoo, chênh lệch về độ dốc nằm giữa 8,1 và 35,4, nên dữ liệu ủng hộ một đường dốc hơn. Với loài quai mũ, nó nằm giữa -13,7 và 17,2. Số không nằm bên trong, mà 10 và -10 cũng vậy. Đừng nói rằng hai độ dốc bằng nhau. Hãy nói rằng 68 con chim quai mũ này không trả lời được.

Hàng `speciesGentoo`, -4251,4, là một cái bẫy. Nó không nói rằng một con Gentoo nhẹ hơn 4 kg. Nó là chênh lệch ở chỗ cánh chèo dài 0 mm, nơi không có con chim nào sống.

## Vì sao một đường lại dốc hơn hai trong ba đường

Hãy nhìn lại biểu đồ bên trái. Độ dốc duy nhất là 49,7, còn khi các đường song song có chung độ dốc thì nó là 40,7. Vẫn những con chim ấy. 9 g kia từ đâu ra?

Chim Gentoo có cánh chèo dài hơn, và với cùng chiều dài cánh chèo chúng cũng nặng hơn. Một đường thẳng không nhìn thấy loài phải leo từ hai loài nhỏ ở góc dưới bên trái lên loài lớn ở góc trên bên phải. Vì thế độ dốc của nó trộn hai thứ: khối lượng thay đổi theo cánh chèo thế nào trong một loài, và các loài khác nhau thế nào. Loài ở đây là một [[lurking-variable|biến ẩn]], và một dấu sao hay một dấu cộng đưa nó ra ánh sáng.

Không con số nào sai. Chúng trả lời những câu hỏi khác nhau, và công thức nói đó là câu nào. Còn một giới hạn nữa đúng cho cả hai. Độ dốc so chim này với chim khác. Không con chim cánh cụt nào trong bảng được đo hai lần, nên không độ dốc nào ở đây nói một con chim nặng thêm bao nhiêu khi nó lớn lên.

::: check chk:f6-15-read-a-row
Trong một nghiên cứu khác có cùng công thức, hàng `flipper` ghi 30 và hàng `flipper:speciesGentoo` ghi -12, đều tính bằng g cho 1 mm, một ví dụ với những con số bịa ra. Độ dốc của Gentoo là bao nhiêu? Đường của Gentoo có đi xuống không?
:::
