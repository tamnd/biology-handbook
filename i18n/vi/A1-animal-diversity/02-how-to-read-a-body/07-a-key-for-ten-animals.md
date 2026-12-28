---
title: Khoá phân loại cho mười con vật
source: content/A1-animal-diversity/02-how-to-read-a-body/07-a-key-for-ten-animals.md
source_hash: cee1bda8
translator: agent:a1-ch02
reviewed_by: ""
---

Ngày 27 tháng 3 năm 1689, Richard Waller trải hai tờ giấy lớn trước Hội Hoàng gia ở London. Trên đó là hình vẽ màu những loài cỏ mọc gần thành phố, xếp thành một bảng. Người có một cây cỏ lạ nhìn rễ, lá và hoa của nó, đi theo bảng, và đến được một cái tên [@griffing2011]. Không ai phải đọc hết một cuốn sách dày để làm việc ấy.

Năm 1778, Jean-Baptiste de Lamarck dùng cùng ý tưởng ấy bằng lời, trong một cuốn sách về cây cỏ nước Pháp. Mỗi bước đưa ra hai câu mô tả, và người đọc chọn câu phù hợp [@griffing2011]. Một danh sách câu hỏi như thế là một [[identification-key>|khoá phân loại]]. Ngày nay người ta vẫn dùng nó ngoài thực địa, trên giấy và trên điện thoại.

## Một khoá làm bằng tay

Hãy làm một khoá cho mười con vật: bọt biển vụn bánh mì, sứa mặt trăng, giun dẹp *Dugesia*, một loài giun tròn, giun đất, ốc sên vườn, bọ sâu bột, nhện vườn, sao biển thường và cá ngựa vằn. Loài giun tròn là *Caenorhabditis elegans*. Nó mảnh đến mức nếu không có kính lúp thì bạn khó mà thấy nó. Nó sống trong cây cỏ đang mục, và các phòng thí nghiệm khắp thế giới nuôi nó [@brenner1974; @celegans1998]. Các câu hỏi lấy từ chương này. @fig:a1-02-key-ten cho thấy khoá ấy.

::: figure fig:a1-02-key-ten {fig=a1-02-key-ten width=1 alt="Một khoá đi từ trái sang phải. Câu hỏi đầu tiên: đầu trước? Có thì dẫn đến: phần cứng? Có thì dẫn đến: chân khớp? Có thì dẫn đến: sáu chân?, câu này tách bọ cánh cứng khỏi nhện. Không thì dẫn đến: vỏ ở ngoài?, câu này tách ốc sên khỏi cá. Không có phần cứng thì dẫn đến: có đốt?, có thì là giun đất, không thì đến: dẹp?, câu này tách giun dẹp khỏi giun tròn. Không có đầu trước thì dẫn đến: đều quanh tâm? Có thì dẫn đến: năm cánh?, câu này tách sao biển khỏi sứa. Không thì dẫn đến bọt biển. Đường liền nghĩa là có, đường đứt nghĩa là không."}
Khoá phân loại cho mười con vật. Hãy theo đường liền nếu câu trả lời là có và đường đứt nếu là không. "Phần cứng" nghĩa là vỏ, lớp da cứng hoặc xương, và "đều quanh tâm" nghĩa là có nhiều hơn một mặt gương.
:::

::: example ex:a1-02-walk-the-key (Một con vật đi qua khoá)
Bạn có một con nhện vườn trong cốc. *Đầu trước?* Có, một đầu có mắt. *Phần cứng?* Có, một lớp da cứng. *Chân khớp?* Có. *Sáu chân?* Không, tám. Khoá dừng ở con nhện, sau bốn câu hỏi.

Bây giờ đến bọt biển. *Đầu trước?* Không. *Đều quanh tâm?* Không. Khoá dừng sau hai câu.

Hãy đếm số câu hỏi cho cả mười con. Bọ cánh cứng, nhện, ốc sên, cá, giun dẹp và giun tròn mỗi con cần bốn câu. Giun đất, sao biển và sứa mỗi con cần ba câu, và bọt biển cần hai câu. Tổng cộng là $6 \times 4 + 3 \times 3 + 2 = 35$, nên trung bình là $35/10 = 3.5$ câu hỏi.
:::

Vì sao trong hình có chín câu hỏi, trong khi bạn không bao giờ cần quá bốn câu? Mỗi câu hỏi chia một nhóm thành hai. Bạn bắt đầu với một nhóm mười con và muốn có mười nhóm một con, nên cần chín lần chia. Nhưng bạn chỉ trả lời những câu nằm trên đường của mình.

Một khoá khác có thể hỏi lần lượt từng con vật: "có phải bọt biển không?", rồi "có phải sứa không?", và cứ thế. Khoá ấy cũng có chín câu hỏi, và người cầm con vật cuối cùng phải trả lời cả chín. Hình dạng của khoá là điều quan trọng. Đường dài nhất có thể ngắn đến đâu?

## Đường dài nhất không thể ngắn hơn mức này

Một câu hỏi có hai câu trả lời, giỏi lắm thì chia đôi được một đống. Nếu còn bốn con vật thì một câu hỏi nữa không thể xong việc, dù bạn hỏi gì đi nữa.

::: proposition prop:a1-02-longest-path-of-a-key (Đường dài nhất của một khoá)
Cho một khoá gồm những câu hỏi có hoặc không, trong đó mỗi loài trong $N$ loài có một điểm cuối riêng, với $N \ge 1$. Khi đó có ít nhất một đường từ điểm đầu đến một điểm cuối có số câu hỏi bằng $\log_2 N$ làm tròn lên, hoặc nhiều hơn.
:::

Số $\log_2 N$ cho biết bạn phải nhân đôi số 1 bao nhiêu lần để được $N$. Với $N = 8$ thì nó bằng 3, vì $2 \times 2 \times 2 = 8$. Tám loài cần một đường có ba câu hỏi, và chín loài cần một đường có bốn.

::: proof
Ta đếm các điểm cuối. Gọi $d$ là số câu hỏi trên đường dài nhất. Ta chứng tỏ rằng khoá có nhiều nhất $2^d$ điểm cuối.

Nếu $d = 0$ thì không có câu hỏi nào. Khoá là một điểm cuối, và $2^0 = 1$. Vậy khẳng định đúng.

Giả sử khẳng định đúng cho những khoá có đường dài nhất ít hơn $d$ câu hỏi. Lấy một khoá có đường dài nhất gồm $d$ câu. Câu hỏi đầu tiên của nó dẫn đến hai khoá nhỏ hơn, một cho câu trả lời có và một cho câu trả lời không. Trong mỗi khoá ấy, đường dài nhất có nhiều nhất $d - 1$ câu hỏi. Vậy mỗi khoá có nhiều nhất $2^{d-1}$ điểm cuối. Cả hai cộng lại có nhiều nhất $2^{d-1} + 2^{d-1} = 2^d$ điểm cuối. Vậy khẳng định cũng đúng cho $d$, và từng bước một, nó đúng cho mọi số.

Mỗi loài có điểm cuối riêng, nên có ít nhất $N$ điểm cuối. Do đó $2^d \ge N$. Điều này nói rằng $d$ ít nhất bằng $\log_2 N$. Số $d$ đếm các câu hỏi, nên nó là số nguyên, và nó ít nhất bằng $\log_2 N$ làm tròn lên.
:::

Với mười con vật: $2^3 = 8$ thì quá nhỏ và $2^4 = 16$ thì đủ. Vậy không khoá nào cho mười con có đường dài nhất dưới bốn câu, và khoá của ta đạt đúng bốn. Đây là câu trả lời cho tiên đoán thứ hai. Với một nghìn loài, mười câu hỏi có thể đủ, vì $2^{10} = 1024$. Với một triệu loài, hai mươi câu có thể đủ, vì $2^{20} = 1048576$.

Các khoá thật dài hơn thế, vì ba lí do. Không phải lần nào cũng có một đặc điểm chia các loài thành hai nửa bằng nhau. Câu hỏi tốt phải dễ trả lời ngoài thực địa, với con non cũng như với con già. Và con người mắc lỗi.

::: example ex:a1-02-mistakes-on-the-path (Một đường dài phải trả giá bao nhiêu?)
Giả sử bạn trả lời đúng mỗi câu hỏi trong 95 trên 100 lần, và chỉ một lần sai cũng dẫn đến điểm cuối sai. Đây là những con số đặt ra. Trên đường có bốn câu hỏi, bạn đến đúng điểm cuối với xác suất
$$ 0.95^4 = 0.81. $$
Trên đường chín câu hỏi của khoá kia, xác suất là $0.95^9 = 0.63$. Đường ngắn không chỉ nhanh hơn. Nó còn cho ít dịp để đi lạc hơn.
:::

::: simulation sim:a1-02-keytree (Nhiều khoá cho cùng những loài) {sim=keytree}
Chương trình `keytree` có mười con vật của riêng nó, trong đó có hải tiêu, cá chép và ong mật, cùng một bảng gồm tám đặc điểm có hoặc không. Bảng được làm bằng tay từ hiểu biết thông thường về các con vật trưởng thành, và nó không có nguồn. Chương trình dựng khoá theo ba cách: hỏi câu chia nhóm đều nhất, hoặc hỏi các đặc điểm theo một thứ tự cố định, hoặc chọn ngẫu nhiên từng câu hỏi. Nó ghi các đường vào `sims/A1/keytree/out/`. Cách chia đều cho đường dài nhất là 4, mức nhỏ nhất mà mệnh đề cho phép, và đường trung bình là 3,4. Chương trình còn thử tất cả 40 320 thứ tự của tám đặc điểm. Chỉ có 4060 thứ tự đạt mức 4, và 5304 thứ tự có đường dài nhất là 7.

*Điều nó bỏ qua.* Mọi câu trả lời trong bảng đều chắc chắn, còn con người thì mắc lỗi. Mọi con vật được gặp thường xuyên như nhau. Chương trình không biết đặc điểm nào dễ nhìn thấy.

*Điều nên thay đổi.* Hãy viết một bảng với mười con vật và chín câu hỏi của chúng ta, rồi đưa nó cho chương trình bằng `-table`. Trước khi chạy, hãy nói cách chia đều sẽ cho đường dài nhất là bao nhiêu.
:::

## Con vật lạ có được chỗ của nó

Bây giờ hãy đưa con vật trong vũng nước đi qua khoá. *Đầu trước?* Có. *Phần cứng?* Nó có các tấm vảy, nhưng không có vỏ, không có lớp da cứng và không có xương. Vậy câu trả lời là không. *Có đốt?* Có, 26 đốt. Khoá nói *giun đất*.

Câu trả lời ấy sai, và nó có ích. Một khoá chỉ biết những loài có trong nó. Bất cứ thứ gì bạn đưa vào cũng đi ra thành một trong mười con. Khoá cho mười con vật sẽ gọi con hổ là nhện hoặc cá. Vì vậy điểm cuối của một khoá là một khẳng định cần kiểm tra: hãy so con vật với bản mô tả, và xem điều gì không khớp. Giun đất không có râu, không có tấm vảy, và không có thuỳ mang tơ ở hai bên.

Nhưng những gì dẫn đến điểm cuối ấy thì khớp: một mặt gương, một đầu trước, không có lớp da cứng, có đốt thật sự, và có tơ mọc thành đôi. Đó là những dấu hiệu của giun đốt. Con vật lạ là một loài giun có đốt sống ở biển, họ hàng của giun đất, khoác một tấm áo vảy. Để biết tên loài, giờ bạn mở một khoá dành cho các loài giun vảy ở bờ biển của bạn.

::: lab lab:a1-02-ten-cards (Mười tấm thẻ, mỗi thẻ hai lí do) {kind=home kit=kitchen hazard=0 minutes=60 days=1 replicates=3 people=none control="cùng mười tấm thẻ ấy được xếp theo màu và kích thước, không dùng các câu hỏi của chương"}
*Câu hỏi.* Các câu hỏi của chương này có dẫn những người khác nhau đến cùng những nhóm cho cùng những con vật không?

*Dự đoán của bạn.* Trong mười tấm thẻ, bạn và một người bạn sẽ xếp bao nhiêu thẻ vào cùng một nhóm? Hãy viết ra một con số cho cách xếp theo vẻ ngoài, và một con số cho cách xếp theo các câu hỏi.

::: safety
Bài thực hành này dùng hình ảnh và không dùng con vật sống nào. Nếu bạn tự chụp ảnh, đừng chạm vào sứa, ốc cối, nhện, sâu bướm hay thú hoang. Hãy để mỗi con vật ở nguyên chỗ của nó, và đặt mỗi hòn đá lại như cũ. Hãy tránh xa sóng và nước sâu.
:::

*Bạn cần.* Bộ 0, từ nhà bếp: mười tấm thẻ giấy, một cây bút chì, một cái gương nhỏ, và mười tấm ảnh hay hình vẽ những con vật mà bạn không gọi tên được. Một người bạn có thể chọn chúng từ một cuốn sách tra cứu và che các tên lại.

*Các bước.*

1. Đánh số các thẻ từ 1 đến 10, và dán lên mỗi thẻ một hình. Người bạn giữ danh sách các nhóm đúng.
2. *Đối chứng.* Hãy xếp các thẻ theo màu và kích thước thành bao nhiêu đống tuỳ ý. Ghi lại các đống. Để người bạn làm như thế ở một cái bàn khác, rồi so sánh.
3. Trộn các thẻ. Lấy thẻ đầu tiên và trả lời bằng cách viết ra: mặt gương, đầu trước, đốt, lỗ mở, phần cứng. Hãy viết "không thấy" ở chỗ mà hình không cho thấy.
4. Xếp con vật vào một nhóm: bọt biển, ruột khoang, giun dẹp, giun tròn, giun đốt, thân mềm, chân khớp, da gai hoặc động vật có xương sống. Hãy nêu hai lí do lấy từ các câu trả lời của bạn.
5. Làm như thế với cả mười thẻ. Để người bạn cũng làm, mà không nhìn tờ giấy của bạn.
6. Đếm số thẻ mà hai bạn đồng ý với nhau, rồi đếm số thẻ mà mỗi người đúng với danh sách.
7. Làm cả bài thực hành với ba bộ, mỗi bộ mười thẻ.

*Từ các số đếm đến một câu trả lời.* Hãy lập một bảng, mỗi bộ thẻ một hàng, với hai cột: xếp theo vẻ ngoài và xếp theo câu hỏi. Trước hết hãy nhìn những thẻ có hai lí do tốt mà nhóm lại sai. Chúng đáng giá hơn những thẻ đúng. Hãy tìm câu hỏi đã dẫn bạn đi lạc.

*Điều gì có thể sai.* Có thể bạn biết con vật ấy, và khi đó các câu hỏi chẳng làm được việc gì. Hãy bỏ thẻ ấy ra. Ảnh chụp che mất phần bụng, nên một câu trả lời còn thiếu là lỗi của tấm ảnh. Ba bộ là ít, nên chênh nhau một thẻ thì không nói lên điều gì.
:::

::: check chk:a1-02-key-for-five
Trong một khoá cho năm loài, đường dài nhất ngắn nhất có thể là bao nhiêu? Hãy vẽ một khoá như thế thành một cây, với các chữ A đến E ở các điểm cuối.
:::

::: check chk:a1-02-tiger
Hãy đưa một con hổ đi qua khoá ở @fig:a1-02-key-ten. Bạn trả lời những gì, và vì sao khoá không nhận ra lỗi của nó?
:::

::: check chk:a1-02-key-is-not-tree
Trong khoá, ốc sên đứng cạnh cá. Điều này có nghĩa là chúng là họ hàng gần không? Hãy nêu lí do.
:::
