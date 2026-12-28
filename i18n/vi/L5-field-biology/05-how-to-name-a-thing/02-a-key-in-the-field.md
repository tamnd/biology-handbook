---
title: Dùng khoá phân loại ngoài thực địa
source: content/L5-field-biology/05-how-to-name-a-thing/02-a-key-in-the-field.md
source_hash: "04130181"
translator: agent:l5-ch05
reviewed_by: ""
---

Trong giờ ấy còn có thêm khách đến khu vườn của cuốn sổ mẫu. Một con nâu và to đậm, một con xù lông như con gấu nhỏ. Người viết đã có danh sách cho từng con, và mở một khoá ra.

Ở Quyển A1 bạn đã làm một khoá cho mười con vật. **Khoá phân loại** là một danh sách câu hỏi về các dấu hiệu, trong đó mỗi câu trả lời dẫn đến câu hỏi kế tiếp hoặc đến một cái tên. Đường dài nhất cho biết bạn có thể phải trả lời bao nhiêu câu, và một khoá chỉ biết những loài có trong nó.

## Sáu vị khách, năm bước

Đây là một khoá nhỏ cho sáu loài côn trùng thường gặp của khu vườn ấy. Khoá cho một con phố ở Huế sẽ có những cái tên khác và hoạt động theo cùng một cách. @fig:l5-05-key-walk vẽ nó thành một cái cây. Các dấu hiệu lấy từ những trang của một trang mạng ghi nhận thiên nhiên [@naturespothoverfly; @naturespotdronefly; @naturespotwasp; @naturespotcarder; @naturespotbumblebee].

1. Râu là hai mẩu ngắn: sang bước 2. Râu dài: sang bước 3.
2. Thon, có vằn vàng: ruồi giả ong vằn đôi, *Episyrphus balteatus*. To đậm và nâu, như ong mật: ruồi giả ong nâu, *Eristalis tenax*.
3. Gần như trụi lông, eo thắt, có vằn đen vàng: ong bắp cày thường, *Vespula vulgaris*. Có lông: sang bước 4.
4. Thon, lông ngắn và thưa: ong mật, *Apis mellifera*. Tròn, có bộ lông dày: sang bước 5.
5. Lưng màu hung toàn bộ: ong nghệ lưng hung, *Bombus pascuorum*. Đen, có vằn vàng và đuôi nhạt: ong nghệ đuôi vàng nâu, *Bombus terrestris*.

::: figure fig:l5-05-key-walk {fig=l5-05-key-walk width=1 alt="Một khoá vẽ thành cái cây mọc sang phải. Bước 1, râu: mẩu ngắn dẫn lên bước 2, dài dẫn xuống bước 3. Bước 2, dáng: thon có vằn cho ruồi giả ong vằn đôi, to đậm và nâu cho ruồi giả ong nâu. Bước 3, thân: gần như trụi cho ong bắp cày thường, có lông dẫn đến bước 4. Bước 4, bộ lông: thưa cho ong mật, dày dẫn đến bước 5. Bước 5, lưng: màu hung cho ong nghệ lưng hung, có vằn cho ong nghệ đuôi vàng nâu. Đường đến ong nghệ lưng hung được vẽ đậm, qua các bước 1, 3, 4 và 5."}
Khoá vẽ thành cây. Đường đậm là lối đi của một vị khách xù lông có lưng màu hung: các bước 1, 3, 4 và 5.
:::

Hãy đi theo đường đậm ở @fig:l5-05-key-walk. Râu dài, vậy sang bước 3. Có lông, vậy sang bước 4. Bộ lông dày, vậy sang bước 5. Lưng màu hung. Bốn câu trả lời dẫn đến ong nghệ lưng hung. Vị khách màu nâu có râu ngắn và chỉ cần hai câu trả lời. Nó là một con ruồi.

Ít câu hỏi như thế thì tách được bao nhiêu loài?

::: proposition prop:l5-05-steps-of-a-key (Số bước của một khoá)
Mỗi bước của khoá có hai câu trả lời, và mỗi điểm cuối giữ một loài. Một khoá có $k$ bước hai ngả trên mỗi đường tách được nhiều nhất $2^k$ loài.
:::

::: proof
Hãy đếm những chỗ mà người đi có thể đứng. Trước bước đầu tiên có một chỗ, là điểm xuất phát, và $2^0 = 1$. Một bước dẫn từ mỗi chỗ đến một trong hai chỗ mới, nên nó nhiều nhất là nhân đôi số chỗ. Sau hai bước có nhiều nhất $2 \times 2 = 4$ chỗ, và sau $k$ bước có nhiều nhất $2^k$.

Sau $k$ bước thì mọi đường đã đến cuối. Vậy có nhiều nhất $2^k$ điểm cuối, và mỗi điểm giữ một loài.
:::

Đường dài nhất của ta có bốn bước, có thể tách $2^4 = 16$ loài, còn khoá thì có sáu. Chương trình `keytree` của Quyển A1 tìm khoá có đường dài nhất là ngắn nhất. Với sáu loài, đường ấy có ít nhất ba bước, vì $2^2 = 4$ là quá ít và $2^3 = 8$ là đủ.

## Khi một bước không khớp

Sớm hay muộn sẽ có lúc cả hai câu trả lời đều có vẻ sai. Thường có bốn lí do. Bạn không nhìn thấy dấu hiệu. Bạn không hiểu một từ. Con vật của bạn còn non, đã sờn cũ hoặc thuộc giới kia. Hoặc loài của nó không có trong khoá. @fig:l5-05-step-strip cho thấy lối ra trong bốn bước.

::: mechanism mech:l5-05-no-fit (Làm gì khi một bước không khớp)
1. *Đánh dấu.* Dừng lại, và đặt một dấu ở bước ấy.
2. *Đi cả hai ngả.* Theo câu trả lời thứ nhất đến cuối, rồi theo câu thứ hai.
3. *So sánh.* Đọc bản mô tả đầy đủ ở mỗi điểm cuối và so với toàn bộ danh sách của bạn, không chỉ với bước vừa rồi. Gạch một điểm cuối khi có một dấu hiệu trong danh sách nói không.
4. *Dừng ở cái tên chung.* Khi còn lại hai điểm cuối, hãy viết tên của nhóm nhỏ nhất chứa cả hai, và dấu hiệu nào sẽ phân xử.

::: figure fig:l5-05-step-strip {fig=l5-05-step-strip width=1 alt="Bốn khung hình. Khung 1, đánh dấu: một chỗ rẽ trên đường với dấu hỏi. Khung 2, đi cả hai ngả: cả hai nhánh của chỗ rẽ được vẽ đậm, mỗi nhánh đến tận cuối. Khung 3, so sánh: hai tấm thẻ của hai điểm cuối bên một danh sách, một dấu hiệu trên thẻ thứ nhất bị gạch chéo. Khung 4, tên chung: hai điểm cuối nằm trong một vòng với chữ Bombus."}
Vẫn khoá ấy, nhưng đi cẩn thận. Ở khung 3 một điểm cuối có thể bị loại. Nếu không điểm nào bị loại thì khung 4 là câu trả lời.
:::
:::

Hãy đọc bản mô tả ở điểm cuối ngay cả khi mọi bước đều khớp. Ong nghệ đuôi trắng, *Bombus lucorum*, không có trong khoá của ta. Nó sẽ đi ra ở một cái tên sai, và khoá không hề báo cho bạn.

Một số khoá trên màn hình cho phép bạn bắt đầu bằng dấu hiệu bất kì, và mỗi dấu hiệu gạch đi những loài không có nó. Một *khoá nhiều lối vào* như thế có ích khi tấm ảnh của bạn không cho thấy bộ phận mà câu hỏi đầu tiên hỏi đến.

## Khoá có dẫn đến đúng tên không?

::: evidence ev:l5-05-woodlouse-keys (Bảy mươi hai sinh viên, mỗi người một con mọt ẩm)
*Câu hỏi.* Người mới bắt đầu đến được đúng tên bao nhiêu lần, và dạng của khoá có quan trọng không?

*Phương pháp.* Mỗi người trong 72 sinh viên nhận một con mọt ẩm sống và một trong ba khoá: khoá trên giấy, chính khoá ấy trên màn hình với các đường dẫn, hoặc một khoá nhiều lối vào. Ai nhận gì là do may rủi quyết định. Bảy mươi mốt người chưa có kinh nghiệm [@morse1996].

*Đối chứng.* Mọi người làm cùng một việc, và mọi người đều thử khoá của mình trên một con mọt ẩm thuộc loài khác trước.

*Kết quả.* Tính chung, 53 trong 72 cái tên là đúng. Với khoá trên giấy, 18 trong 24 đúng, với các đường dẫn là 16, và với khoá nhiều lối vào là 19. Con đường quan trọng hơn. *Philoscia muscorum* nằm sau 6 bước, và 20 trong 24 sinh viên gọi đúng tên nó. *Armadillidium vulgare* nằm sau 7 bước, và 19 người gọi đúng. *Porcellio scaber* nằm sau 11 bước, và 14 người gọi đúng.

*Loại trừ.* Việc người mới bắt đầu có một khoá tốt thì gần như lần nào cũng đúng.

*Còn bỏ ngỏ.* Với 24 sinh viên mỗi nhóm, 16 và 19 quá gần nhau để nói ai thắng. Các loài cũng khác nhau ở nhiều điều hơn là độ dài của đường.
:::

Đây là câu trả lời cho câu hỏi thứ nhất của phần Tiên đoán: 4 trong 24 người thất bại trên đường 6 bước và 10 trong 24 người trên đường 11 bước, tức là $10 / 4 = 2.5$ lần nhiều hơn. Độ dài có giải thích được nhiều đến thế không? Giả sử một sinh viên đi đúng mỗi bước trong 96 trên 100 lần, dù bước ấy ở đâu.

::: example ex:l5-05-steps-add-up (Lỗi nhỏ trên đường dài)
Mọi bước đều phải đúng, nên hãy nhân 0,96 với chính nó, mỗi bước một lần.

*Sáu bước.* $0.96^6 = 0.78$. Các sinh viên đạt $20 / 24 = 0.83$.

*Bảy bước.* $0.96^7 = 0.75$. Họ đạt $19 / 24 = 0.79$.

*Mười một bước.* $0.96^{11} = 0.64$. Họ đạt $14 / 24 = 0.58$.

*Ý nghĩa.* Một con số cho mọi bước đến gần cả ba kết quả. Một bước tốt 96 lần trong 100 nghe có vẻ an toàn, nhưng mười một bước như thế dẫn một phần ba số lượt đi đến tên sai.
:::

::: check chk:l5-05-two-ends
Ở một bước đáng ngờ, bạn đi cả hai ngả và đến ong nghệ đuôi vàng nâu và ong mật. Danh sách của bạn viết "lông dày, tròn". Bạn làm gì?
:::

## Mười phút: một khoá cho năm vật

Hãy lấy năm chiếc lá rụng, năm cây cỏ dại bên tường hoặc năm chiếc giày bên cửa. Viết bốn câu hỏi, mỗi câu có hai câu trả lời, sao cho mỗi vật có điểm cuối riêng. Hãy hỏi về bộ phận chứ đừng hỏi về cảm tưởng: "mép lá có răng cưa", chứ không phải "trông xù xì". Đưa khoá cho người khác và xem họ dừng lại ở đâu. Bước ấy cần lời lẽ tốt hơn. Hãy làm ở ngoài lòng đường, đừng chạm vào cây mà bạn không biết, và để nguyên những cây đang sống.
