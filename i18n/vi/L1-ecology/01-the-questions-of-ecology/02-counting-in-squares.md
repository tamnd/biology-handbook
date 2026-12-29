---
title: Đếm trong các ô vuông
source: content/L1-ecology/01-the-questions-of-ecology/02-counting-in-squares.md
source_hash: "198f917a"
translator: agent:l1-ch01
reviewed_by: ""
---

Trên bờ cỏ giữa hai thửa ruộng lúa mọc một loài cây nhỏ có hoa tím. Có quá nhiều cây để đếm hết trước khi trời tối. Vậy bạn lấy một khung dây, mỗi cạnh một mét, đặt xuống và đếm những gì ở bên trong. Rồi bạn lại đặt nó xuống ở một chỗ khác. Một ô để đếm như thế gọi là [[quadrat>|ô vuông]].

Những ô đầu tiên có 0, 7, 0 và 1 cây. Khác nhau bao nhiêu là bình thường, và khi nào thì chính sự khác nhau ấy nói với bạn điều gì?

## Ba cánh đồng có cùng trung bình

@fig:l1-01-three-patterns cho thấy ba cánh đồng. Mỗi cánh đồng có 32 cây, và mỗi cánh đồng được chia thành 16 ô vuông. Vậy trung bình là 2 cây cho mỗi ô ở cả ba.

::: figure fig:l1-01-three-patterns {fig=l1-01-three-patterns width=1 alt="Ba cánh đồng hình vuông, mỗi cánh đồng được những đường mảnh chia thành 16 ô bằng nhau, với 32 chấm là cây trong mỗi cánh đồng. Hình a, đều: hai chấm trong mỗi ô nhỏ, thành hàng ngay ngắn. Hình b, ngẫu nhiên: các chấm nằm rải rác, một ô nhỏ có 6 chấm, một ô không có chấm nào, và các ô khác có từ 1 đến 3 chấm. Hình c, thành cụm: các chấm đứng thành hai nhóm dày, bốn ô nhỏ có 10, 9, 6 và 5 chấm, hai ô có 1 chấm, và mười ô trống."}
Ba cánh đồng được đặt ra, mỗi cánh đồng có 32 cây và trung bình 2 cây trong một ô. (a) Đều. (b) Mỗi cây được đặt xuống một cách ngẫu nhiên. (c) Thành cụm. Trung bình không phân biệt được chúng.
:::

Trung bình không thấy được sự khác nhau mà mắt bạn thấy ngay. Để đo nó, hãy lập một danh sách. Bao nhiêu ô không có cây nào, bao nhiêu ô có một cây, và cứ thế tiếp tục?

| Số cây trong một ô | Số ô, đều | Số ô, ngẫu nhiên | Số ô, thành cụm |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 10 |
| 1 | 0 | 6 | 2 |
| 2 | 16 | 4 | 0 |
| 3 | 0 | 4 | 0 |
| 5 | 0 | 0 | 1 |
| 6 | 0 | 1 | 1 |
| 9 | 0 | 0 | 1 |
| 10 | 0 | 0 | 1 |

Cột của cánh đồng ngẫu nhiên trả lời câu hỏi đầu tiên trong phần tiên đoán của bạn. Khi sự ngẫu nhiên đặt cây xuống, chỉ khoảng một phần tư số ô có đúng số trung bình. Sự ngẫu nhiên không rải mọi thứ cho đều. Nó tạo ra những chỗ trống và những đám đông nhỏ.

Con số đo độ trải là [[variance|phương sai]]: lấy khoảng cách từ mỗi số đếm đến trung bình, bình phương nó, cộng lại, rồi chia cho số ô bớt đi một. Với cánh đồng đều, mọi khoảng cách là 0, nên phương sai là 0. Với cánh đồng ngẫu nhiên, phép tính như sau.

| Số đếm | Khoảng cách đến trung bình 2 | Bình phương | Số ô có số đếm này | Tích |
| --- | --- | --- | --- | --- |
| 0 | thấp hơn 2 | 4 | 1 | 4 |
| 1 | thấp hơn 1 | 1 | 6 | 6 |
| 2 | 0 | 0 | 4 | 0 |
| 3 | cao hơn 1 | 1 | 4 | 4 |
| 6 | cao hơn 4 | 16 | 1 | 16 |
| Tổng | | | 16 | 30 |

Phương sai là $30/15 = 2.0$. Nó bằng trung bình. Với cánh đồng thành cụm, tổng là 180 và phương sai là $180/15 = 12$, gấp sáu lần trung bình.

Cánh đồng này được chọn vì nó khớp chính xác như thế. Nhưng quy luật đứng sau nó không phải là tình cờ.

::: model mod:l1-01-random-squares (Cây được đặt xuống một cách ngẫu nhiên) {lean="none: a small computation with expected values, left as an exercise of this chapter"}
*Giả thiết.* Một cánh đồng được chia thành $m$ ô bằng nhau, và có $n$ cây mọc trong đó. Mỗi cây ở trong ô nào cũng với cùng một xác suất, dù các cây khác ở đâu.

*Kết quả.* Số đếm trung bình là $n/m$. Qua nhiều cánh đồng như thế, phương sai của các số đếm tính trung bình cũng là $n/m$. Vậy phương sai chia cho trung bình vào khoảng 1.

*Khi nào mô hình sai.* Trên những cánh đồng thật, hạt rơi gần cây mẹ, đất khác nhau từng bước chân, và cây lớn che bóng những cây nhỏ ở gần. Mỗi điều này phá vỡ một trong hai giả thiết.
:::

Vậy [[variance-to-mean-ratio|tỉ số phương sai trên trung bình]] là cái thước để đo kiểu phân bố. Nó gần 1 khi mỗi cây đứng mà không liên quan gì đến các cây khác. Nó nhỏ hơn 1 với cánh đồng đều và lớn hơn 1 với các cụm. Hãy kiểm tra trường hợp giới hạn: khi cả 32 cây ở trong một ô, phương sai là 64, và tỉ số là 32.

Xa 1 bao nhiêu thì gọi là xa? Sự ngẫu nhiên cũng làm tỉ số dịch đi. Một chương trình Python ngắn chạy cho chương này đã ném 32 điểm lên 16 ô, 100 000 lần. Khoảng giữa chứa 95 phần trăm các tỉ số nằm từ 0,47 đến 1,8, và tỉ số lớn nhất là 4,0. Tỉ số 6 của cánh đồng thành cụm không xuất hiện lần nào.

::: simulation sim:l1-01-quadrat (Ô vuông trên ba cánh đồng) {sim=quadrat}
Chương trình `quadrat` ném ô vuông lên ba cánh đồng và đếm số cây trong mỗi ô. Các con số là tự đặt ra: mỗi cánh đồng rộng 100 m x 100 m và có 4 cây trên mỗi mét vuông. Ở cánh đồng thứ nhất, ngẫu nhiên chọn chỗ của từng cây. Ở cánh đồng thứ hai, cây mọc thành từng nhóm 10 cây, quây sát một tâm do ngẫu nhiên chọn. Ở cánh đồng thứ ba, mặt đất chia thành các ô nửa mét, mỗi ô có một cây. Chương trình ném 1 000 ô vuông cạnh một mét và ghi số đếm vào `sims/L1/quadrat/out/`. Trung bình ở cả ba cánh đồng đều gần 4: 3,93; 4,01 và 3,95. Phương sai thì khác xa nhau: 3,86; 19,27 và 1,28. Phương sai chia cho trung bình là 0,98 khi cây mọc ngẫu nhiên, 4,81 khi mọc thành nhóm và 0,32 khi mọc đều. Giá trị đúng là 1,00; 4,97 và 0,31.

*Điều nó bỏ qua.* Mặt đất chỗ nào cũng như nhau. Ở một cánh đồng thật, chỗ ẩm cũng làm cây mọc thành cụm, nên tỉ số lớn hơn 1 không cho biết điều gì đã tạo ra các cụm. Người đếm không bỏ sót cây nào, và ô vuông rơi được ở mọi chỗ.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./L1/quadrat -squares 20`, rồi chạy lại với `-seed 2`. Tỉ số của cánh đồng thứ nhất lần lượt là 1,02 và 1,43, nên tỉ số từ 20 ô vuông nói lên rất ít. Sau đó hãy chạy với `-size 0.2`, tức là ném những ô vuông cạnh 20 cm. Trước hết hãy nói những ô nhỏ như vậy có còn thấy được các nhóm cây không.
:::

## Mười sáu ô hạ khô thảo

Loài hoa tím trên bờ ruộng có thể là hạ khô thảo, *Prunella vulgaris*. Năm 1932 A. R. Clapham in các số đếm của loài cây này trong 16 ô, mỗi ô một mét vuông. Trung bình là 24 cây, và phương sai là 565,3 [@krebs2017].

::: example ex:l1-01-self-heal (Đọc mười sáu ô vuông)
Tỉ số là $565.3/24 = 23.6$. Với 16 ô, sự ngẫu nhiên cho các tỉ số lên đến khoảng 1,8. Vậy cây mọc thành những cụm rõ rệt.

Các cụm cũng làm cho trung bình kém chắc chắn. [[standard-error|Sai số chuẩn]] của nó là căn bậc hai của phương sai chia cho số ô: $\sqrt{565.3/16} = 5.9$ cây. Nếu cây mọc ngẫu nhiên, phương sai sẽ là 24, và sai số chuẩn sẽ là $\sqrt{24/16} = 1.2$ cây. Các cụm làm cho cùng một công sức kém chính xác đi năm lần.
:::

Tập L5 chỉ cách đặt các ô sao cho trung bình là công bằng. Ở đây một câu hỏi khác quan trọng hơn. Cụm cây cho bạn biết gì về *nguyên nhân* của nó?

## Kiểu phân bố không nêu tên nguyên nhân

Hạ khô thảo bò lan. Một thân cây chạm đất thì ra rễ, nên cây con đứng gần cây già. Điều đó tạo ra các cụm. Nhưng hạt rơi gần cây mẹ cũng tạo ra các cụm. Và nếu bờ ruộng có chỗ ẩm và chỗ khô, cây sẽ tụ lại ở những chỗ ẩm. Ba nguyên nhân, một kiểu phân bố.

Vậy một số đếm trả lời câu "có điều gì cần giải thích không?" chứ không bao giờ trả lời câu "điều gì giải thích nó?". Để phân biệt các nguyên nhân, hãy tìm một điều mà chúng tiên đoán khác nhau. Nếu cây bò lan, hãy đào hai cây đứng cạnh nhau và tìm đoạn thân nối giữa chúng. Nếu đất ẩm là nguyên nhân, thì những chỗ ẩm không có cây mẹ cũng phải mọc đầy khi bạn gieo hạt ở đó. Thêm nhiều ô vuông cùng loại không làm được điều đó.

Bây giờ hãy mang cái khung ra ngoài trời.

::: lab lab:l1-01-one-square-metre (Một mét vuông qua bốn mùa) {kind=activity kit=kitchen hazard=1 minutes=60 days=4 season=any replicates=4 people=none control="một ô thứ hai trên một loại mặt đất khác, được đếm trong cùng ngày"}
*Câu hỏi.* Những gì sống trên một mét vuông gần bạn, và danh sách ấy thay đổi thế nào trong năm?

*Tiên đoán của bạn.* Hãy viết ra trước khi đi: bạn sẽ tìm thấy bao nhiêu loại sinh vật, và loại nào sẽ nhiều nhất? Ô thứ hai có chung hơn một nửa số đó không?

::: safety
Hãy chọn một chỗ xa ô tô, xe máy và mặt nước, trên đất công cộng hoặc được chủ đất cho phép. Trẻ em đi cùng người lớn. Hãy xem bằng mắt và bút chì, không bằng ngón tay, và không bao giờ thò tay vào hang hay dưới hòn đá, vì có thể có rắn, bọ cạp và kiến đốt. Không chạm vào ốc, phân hay xác động vật. Mặc quần áo dài và đi giày kín để tránh ve và muỗi, đội mũ, và mang theo nước. Gặp chó lạ thì đi ra xa chầm chậm. Không ra ngoài khi trời nắng nóng gay gắt, và vào nhà ngay khi nghe tiếng sấm đầu tiên. Không ăn thứ gì bạn tìm thấy, và rửa tay sau đó.
:::

*Bạn cần.* Bốn mét dây và bốn hòn đá nhỏ, giấy và bút chì, một chiếc đồng hồ, và một điện thoại để chụp ảnh nếu có.

*Các bước.*

1. Chọn hai loại mặt đất: chân một bức tường hay gốc một cây ven đường, một bãi cỏ, một bờ cỏ cạnh ruộng lúa. Trên mỗi loại, đặt dây thành một hình vuông cạnh một mét. Đừng chọn chỗ có nhiều thứ nhất. Hãy bước mười bước từ lối đi, mắt nhìn về phía chân trời, và đặt nó ở nơi bạn dừng.
2. Vẽ hình vuông và ghi vào đó những gì không di chuyển: đá, khóm cỏ, đất trống, bức tường.
3. Trong mười phút, ghi lại mỗi loại sinh vật. Có tên thì tốt, và "kiến nhỏ màu đỏ, 3 mm" cũng đủ tốt. Chụp một tấm ảnh cho mỗi loại.
4. Dùng mắt chia hình vuông thành 16 ô nhỏ. Với một loài cây phổ biến, ghi số đếm của nó trong từng ô của 16 ô.
5. Đếm số kiến đi qua một cạnh trong một phút. Làm ba lần.
6. Quay lại mỗi mùa, đúng ô vuông ấy, vào cùng giờ trong ngày.

| Ngày, giờ, thời tiết | Ô vuông | Số loại cây | Số loại động vật | Loại nhiều nhất | Kiến trong một phút | Phương sai chia cho trung bình |
| --- | --- | --- | --- | --- | --- | --- |
| | thứ nhất | | | | | |
| | thứ hai | | | | | |

*Các con số nói gì.* Tính tỉ số từ bước 4. Nếu nó lớn hơn 1,8, hãy nêu hai nguyên nhân có thể tạo ra các cụm, và một lần quan sát giúp phân biệt chúng.

*Điều gì có thể sai.* Mười phút của một người quan sát bỏ sót những gì nhỏ, những gì ẩn nấp và những gì ra vào ban đêm. Hai ô vuông không đại diện cho hai loại mặt đất: muốn so sánh bãi cỏ với chân tường, bạn cần nhiều ô của mỗi loại, chọn bằng cách rút thăm.

*Để nơi đó như cũ.* Không hái gì, không lật hòn đá nào, mang dây về nhà và không đem sinh vật nào sang nơi khác.

*Giữ hồ sơ.* Nếu bạn chia sẻ nó, hãy bỏ địa chỉ nhà bạn và tên người, và giấu vị trí của loài hiếm. Nếu bạn dưới 13 tuổi, hãy giữ nó trên giấy.

*Tiếp theo.* Hãy giữ ô vuông này, và ở các chương sau hãy hỏi trong đó cái gì ăn cái gì và năng lượng của nó đến từ đâu.
:::

::: check chk:l1-01-same-mean
Hai bờ ruộng có trung bình 5 cây trên mỗi mét vuông, tính từ 16 ô. Phương sai là 5,5 ở bờ thứ nhất và 60 ở bờ thứ hai. Bạn nói được gì về mỗi bờ, và không nói được gì?
:::
