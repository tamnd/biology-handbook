---
title: Danh sách vẫn dài thêm
source: content/L5-field-biology/12-a-fair-sample/06-the-list-that-still-grows.md
source_hash: "9357793e"
translator: agent:l5-ch12
reviewed_by: ""
---

Bạn đứng bên một hàng rào cây đang nở hoa và ghi từng loài côn trùng. Vị khách đầu tiên là loài mới. Vị khách thứ mười lại là ong mật. Sau một giờ vẫn có một con ong bắp cày mà bạn chưa thấy trước đó. Đến lúc này *đáng ra* bạn phải có bao nhiêu loài?

Hãy bắt đầu với một hàng rào đơn giản. Sáu loài đến thăm nó, tất cả thường xuyên như nhau, và mỗi lượt đến là do ngẫu nhiên. Hàng rào này là một con xúc xắc. Sáu mặt là các loài, và một lần ném là một lượt đến.

::: example ex:l5-12-faces-of-a-die (Bao nhiêu mặt trong sáu lần ném?)
*Một mặt, một lần ném.* Xác suất để một lần ném không ra mặt bốn là $5 / 6 = 0.833$.

*Một mặt, sáu lần ném.* Cả sáu lần ném phải lần lượt bỏ lỡ nó. Hãy nhân sáu lần: $(5 / 6)^6 = 0.335$. Trong khoảng một phần ba số lượt thử, mặt bốn hoàn toàn không ra.

*Mọi mặt.* Mỗi mặt được thấy trong các lượt thử còn lại, $1 - 0.335 = 0.665$. Trung bình bạn thấy $6 \times 0.665 = 3.99$ mặt, và hai mặt còn thiếu.

*Mười hai lần ném.* $6 \times (1 - (5 / 6)^{12}) = 5.33$ mặt. Gấp đôi công việc cho thêm một phần ba.
:::

Bây giờ hãy nói như thế cho số loài bất kì. Bằng lời: tìm xác suất để một lần gặp bỏ lỡ một loài. Nhân nó với chính nó, mỗi lần gặp một lần. Phần còn thiếu cho đủ một là xác suất loài ấy có trong danh sách của bạn. Nhân phần đó với số loài. Hãy viết $S$ cho số loài sống ở đó và $n$ cho số con vật bạn đã thấy.

::: model mod:l5-12-equal-species (Danh sách từ các loài phổ biến như nhau) {lean="none: a mean of independent draws, worked out in words in the example before it"}
*Giả định.*

1. Có $S$ loài, và loài nào cũng phổ biến như nhau.
2. Mỗi lần gặp là một con vật, và loài của nó do ngẫu nhiên.
3. Một lần gặp không làm thay đổi lần tiếp theo.
4. Bạn gọi đúng tên từng con vật.

*Kết quả.* Sau $n$ lần gặp, số loài chờ đợi trong danh sách là
$$ S \left( 1 - \left( 1 - \frac{1}{S} \right)^n \right) $$

*Chỗ nó thất bại.* Các loài thật không phổ biến như nhau, và con vật cũng như cây cỏ đến theo nhóm. Khi đó danh sách dài ra chậm hơn thế này.
:::

::: example ex:l5-12-fifty-kinds (Năm mươi loài, hai mươi lần gặp mỗi giờ)
Một nơi có 50 loài phổ biến như nhau, và bạn thấy 20 con vật trong một giờ. Các con số là tự đặt.

*Giờ thứ nhất.* $50 \times (1 - (1 - 1 / 50)^{20}) = 16.6$ loài.

*Giờ thứ hai.* Sau 40 lần gặp là $50 \times (1 - (1 - 1 / 50)^{40}) = 27.7$, nên $27.7 - 16.6 = 11.1$ loài là mới.

*So sánh.* Bước tăng ngắn lại, dù chẳng ai mệt cả.
:::

::: simulation sim:l5-12-effort (Hai nơi có năm mươi loài) {sim=effort}
Hai nơi, mỗi nơi có 50 loài, và bạn thấy 20 con vật trong một giờ. Ở nơi đều, mọi loài phổ biến như nhau. Ở nơi không đều, loài thứ hai phổ biến bằng một nửa loài thứ nhất, loài thứ ba bằng một phần ba, và cứ thế tiếp. Chương trình đi mỗi nơi 2 000 lần, mỗi lần 20 giờ.

Trong ba giờ đầu, nơi đều cho 16,6, 11,1 và 7,4 loài mới, đúng như công thức. Nơi không đều cho 12,5, 7,1 và 5,1. Để tìm được 45 trong 50 loài cần 114 lần gặp ở nơi đều và 291 lần ở nơi không đều.

*Điều nó bỏ qua.* Các cụm, các mùa và những lần gọi sai tên.
:::

Vậy với 12 loài trong giờ thứ nhất, hãy chờ đợi ít loài mới hơn trong giờ thứ hai. Bao nhiêu thì tùy vào số loài sống ở đó.

## Trở lại khu rừng

Ô rừng trên đảo Barro Colorado có 225 loài trong số những cây dày ít nhất 10 cm. Chúng tôi đã tính số loài trung bình trong một hecta, trong hai hecta, và cứ thế đến 50. @fig:l5-12-species-effort có cả hai đường cong.

::: figure fig:l5-12-species-effort {fig=l5-12-species-effort width=1 alt="Số loài tìm thấy, từ 0 đến 250, theo số hecta đã tìm, từ 0 đến 50. Một đường cong nét đứt, các loài phổ biến như nhau, ở mức 192 tại một hecta và chạm giới hạn 225 của nó trước năm hecta. Một đường cong nét liền, khu rừng, ở mức 91 tại một hecta, 159 tại năm, 183 tại mười và 208 tại 25, và chỉ đến 50 mới đạt 225."}
Đường nét liền là khu rừng, tính từ bảng của [@condit2002]. Đường nét đứt là công thức cho 225 loài phổ biến như nhau với cùng số cây.
:::

Ở một hecta, với trung bình 429 cây, công thức chờ đợi 192 loài, còn khu rừng có 91. Hai điều kìm đường cong thật xuống.

*Một số loài phổ biến, và nhiều loài hiếm.* Năm loài phổ biến nhất có 28 trong mỗi 100 cây, còn 19 loài chỉ có một cây duy nhất trong cả ô rừng. Các loài phổ biến lấp đầy danh sách của bạn bằng những lần lặp lại. Ngay cả 429 cây riêng lẻ, rút ngẫu nhiên từ cả 50 hecta, cũng chỉ có khoảng 104 loài.

*Hàng xóm thì giống nhau.* Các cây cùng một loài đứng gần nhau. Vì thế 429 cây từ một hecta chỉ có 91 loài, ít hơn 13 loài so với 429 cây từ khắp nơi. Những cái cụm đã làm hỏng phép đếm *Gustavia* của bạn cũng làm chậm danh sách của bạn.

Vậy hãy chờ đợi một danh sách thật dài ra chậm hơn công thức, và kéo dài lâu hơn.

## So sánh hai danh sách thế nào

1. *So sánh ở cùng một nỗ lực.* Cắt danh sách dài hơn về thời gian, diện tích hay số con vật của danh sách ngắn hơn. Tập L2 làm việc này bằng phép tính và gọi nó là [[rarefaction>|phép quy về cùng cỡ mẫu]].
2. *Nhìn vào đoạn cuối của đường cong.* Nếu giờ cuối cùng mang lại nhiều tên mới, thì danh sách nói "ít nhất là".
3. *Dùng những loài mà bạn chỉ thấy một lần.* Với quy tắc của Anne Chao, trong chương cuối của Tập A1, chúng cho một giới hạn dưới của số loài bạn đã bỏ sót.

Còn một giới hạn: mười buổi sáng xem chim không cho thấy con cú.

## Mười phút

Hãy ném một con xúc xắc sáu lần và đếm số mặt khác nhau. Làm như vậy mười lần, và lấy trung bình. Quy tắc nói 3,99, và trung bình của bạn phần lớn sẽ nằm giữa 3,5 và 4,5. Sau đó gọi các mặt 1 đến 3 là "chim sẻ", 4 và 5 là "bồ câu", và 6 là "bói cá", rồi đếm số loài trong ba lần ném. Bạn hay bỏ lỡ loài nào nhất?

::: check chk:l5-12-new-in-the-last-hour
Hai người liệt kê cây cỏ của hai bãi đất đường sắt, mỗi người một bãi. Sau ba giờ người thứ nhất có 60 loài, và giờ cuối cho 12 loài mới. Người thứ hai có 52 loài, và giờ cuối cho một loài. Bãi nào có nhiều loài hơn? Bạn sẽ làm gì tiếp theo?
:::

::: check chk:l5-12-ten-kinds
Một cái ao có mười loài côn trùng nước phổ biến như nhau. Bạn chờ đợi bao nhiêu loài sau mười lần gặp? Dùng $(0.9)^{10} = 0.349$.
:::

Những câu hỏi ấy trở lại ở mỗi cỡ của sự sống.
