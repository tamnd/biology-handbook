---
title: Gà gô và con giun
source: content/L1-ecology/10-living-in-and-with-others/03-the-grouse-and-the-worm.md
source_hash: "fc3c8b9b"
translator: agent:l1-ch10
reviewed_by: ""
---

Trên những vùng đồi thạch nam của Scotland và miền bắc nước Anh có một loài chim tròn màu nâu ăn cây thạch nam, gà gô đỏ, *Lagopus scotica*. Người ta săn nó từ lâu và ghi lại đã bắn được bao nhiêu con. Những cuốn sổ săn ấy đã cũ, và có nhiều cuốn. Một nhóm nghiên cứu gom hơn 300 chuỗi số liệu từ 289 vùng đồi [@haydon2002]. Trên nhiều vùng, số chim tăng vài năm, sụp xuống, rồi lại tăng. Ở những vùng như thế, thời gian trung bình từ lần sụp này đến lần sụp sau là 8,3 năm.

Vì sao một loài chim có cả một vùng đồi thạch nam lại trở nên hiếm sau mỗi vài năm? Một mùa xuân lạnh có thể gây một lần sụp, nhưng mùa xuân lạnh không đến theo nhịp đều như vậy. Loài chim ấy có một vị khách, một con giun mảnh, *Trichostrongylus tenuis*, sống trong ruột tịt của nó, thường là hàng nghìn con [@seivwright2005]. Chim có nhiều giun nuôi được ít con non hơn. Giun gây ra những lần sụp ấy, hay chúng chỉ nằm trong những con chim vốn đã yếu?

## Một vòng lặp có độ trễ

Trước hết hãy xem một con giun làm được điều đó bằng cách nào. @fig:l1-10-worm-loop cho thấy bốn bước.

::: mechanism mech:l1-10-worm-loop (Giun làm số lượng lên xuống ra sao)
1. *Nhiều chim, ít giun.* Chim sinh sản tốt, và số lượng tăng. Giun trong ruột chúng đẻ trứng, và trứng rơi cùng phân xuống mặt đồi.
2. *Ấu trùng chờ trên cây thạch nam.* Nơi chim đứng dày, nhiều ấu trùng tìm được một cái miệng hơn. Số giun trong mỗi con chim tăng, nhưng việc đó cần thời gian.
3. *Nhiều giun, ít chim non.* Những con chim mang nhiều giun nuôi được ít con non hơn, và nhiều con trong số chúng chết. Số lượng giảm.
4. *Ít chim.* Phần lớn ấu trùng giờ chết trước khi có con chim nào ăn chúng. Số giun trong mỗi con giảm, và chim lại sinh sản tốt.

::: figure fig:l1-10-worm-loop {fig=l1-10-worm-loop width=1 alt="Một dải bốn hình vẽ về một vùng đồi. Hình a: sáu con gà gô đứng giữa cây thạch nam, và mỗi con có một ô cửa nhỏ trên mình với một con giun. Hình b: bảy con gà gô, và nhiều chấm nhỏ, tức là ấu trùng, nằm trên cây thạch nam. Hình c: còn bốn con gà gô, con nào cũng có nhiều giun trong ô cửa. Hình d: hai con gà gô trên vùng đồi rộng, mỗi con một con giun, và ít chấm trên cây thạch nam."}
Vòng lặp vẽ với những con số bịa ra. Giun và ấu trùng của nó có màu sẫm. Ở (b) chim đông trong khi số giun trong mỗi con còn tăng. Ở (c) số giun cao khi chim đã bắt đầu giảm. Sau (d) lại đến (a).
:::
:::

Độ trễ là phần quan trọng nhất. Nếu mỗi con chim mới mang giun của nó đến ngay, sự tăng sẽ chậm lại êm ả rồi dừng. Chương 7, Điều gì chặn các con số lại, có một cái phanh như thế. Ở đây cái phanh đến muộn một hai năm. Khi ấy đã có quá nhiều chim, và cú giảm đi quá xa.

Bạn có thể đi qua vòng ấy bằng bút chì. Gọi $G$ là số gà gô sinh sản trên một kilômét vuông và $w$ là số giun trung bình trong mỗi con, tính bằng nghìn con. Hãy lấy hai quy tắc bịa ra cho một năm. Mỗi con chim để lại $1.5 - 0.25 w$ con chim cho mùa xuân sau, tức là giun làm mất chim non. Số giun trong mỗi con được nhân với $G/100$, nên nó tăng ở nơi có hơn 100 con chim. Chỗ ở chỉ đủ cho nhiều nhất 150 con.

| Năm | Gà gô $G$ | Số giun $w$ | Số chim mỗi con để lại, $1.5 - 0.25 w$ | Thừa số của số giun, $G/100$ |
| --- | --- | --- | --- | --- |
| 0 | 120 | 2,0 | 1,0 | 1,2 |
| 1 | 120 | 2,4 | 0,9 | 1,2 |
| 2 | 108 | 2,9 | 0,78 | 1,08 |
| 3 | 84 | 3,1 | 0,72 | 0,84 |
| 4 | 61 | 2,6 | 0,84 | 0,61 |
| 5 | 51 | 1,6 | 1,1 | 0,51 |

Hãy nhìn các năm từ 2 đến 4. Chim đã giảm trong khi số giun trong mỗi con còn tăng. Tính tiếp vài năm, và chim leo trở lại, đạt 144 con ở năm 9. @fig:l1-10-worm-model cho thấy mười hai năm.

::: figure fig:l1-10-worm-model {fig=l1-10-worm-model width=0.9 alt="Một biểu đồ đường. Trục ngang là năm từ 0 đến 11, trục dọc là số gà gô trên một kilômét vuông từ 0 đến 160. Đường liền, không điều trị, bắt đầu ở 120, giảm xuống 51 ở năm 5 và leo lên 150 ở năm 10. Đường đứt, mỗi mùa xuân bỏ đi một nửa số giun, tăng từ 120 lên 150 ở năm 1 và ở lại đó."}
Hai quy tắc bịa ra trong mười hai năm. Đường liền: không con chim nào được điều trị. Đường đứt: mỗi mùa xuân, trước khi chim sinh sản, một nửa số giun bị loại đi. Đây là một mô hình và không phải số đếm chim thật.
:::

Mô hình nói nhiều hơn chuyện một vòng lặp có thể xảy ra. Nó đưa ra một dự đoán có thể sai: loại giun đi, và cú sụp sẽ không đến. Nó bỏ qua nhiều thứ: việc săn bắn, diều hâu, mùa xuân lạnh, và những cuộc tranh giành của con trống.

## Loại giun đi

::: evidence ev:l1-10-grouse (Gà gô không có giun)
*Câu hỏi.* Giun có gây ra những lần sụp của gà gô không?

*Phương pháp.* Peter Hudson, Andy Dobson và Dave Newborn làm việc trên những vùng đồi ở miền bắc nước Anh, nơi số gà gô lên rồi xuống. Trước khi một lần sụp đến kì, chim của vài quần thể được cho một loại thuốc diệt giun [@hudson1998].

*Đối chứng.* Các quần thể khác cùng loại được để nguyên.

*Kết quả.* Việc điều trị làm giảm số giun, và nó ngăn được cú sụp ở các quần thể được điều trị.

*Loại trừ.* Giun chỉ nằm trong những con chim chết vì lí do khác. Nếu đúng như thế, việc điều trị sẽ thay đổi số giun mà không thay đổi cú sụp.

*Còn bỏ ngỏ.* Số lượng được đọc từ số chim mà thợ săn bắn được. Phép thử cho biết điều gì xảy ra ở một lần sụp. Nó không cho biết riêng giun có tạo ra trọn vòng từ lần sụp này đến lần sụp sau không.
:::

Đây trở thành trường hợp trong sách giáo khoa về một vật kí sinh điều khiển vật chủ. Rồi người ta làm lại phép thử với một thiết kế khác.

::: evidence ev:l1-10-grouse-again (Cùng câu hỏi, đếm trên mặt đất)
*Câu hỏi.* Giun có giải thích được chu kì không, khi ta theo dõi cả những khu đất trong vài năm?

*Phương pháp.* Stephen Redpath và các cộng sự chọn hai vùng, mỗi vùng có hai khu rộng một kilômét vuông. Ở một khu trong mỗi cặp, họ làm giảm số giun của chim, trong bốn năm số lượng đi xuống [@redpath2006].

*Đối chứng.* Khu kia của mỗi cặp không được điều trị.

*Kết quả.* Khi có ít giun hơn, chim có lứa con đông hơn và đứng dày hơn vào mùa thu và mùa xuân. Nhưng cú giảm mùa thu chỉ yếu đi ở một trong hai vùng. Cú giảm mùa xuân chỉ yếu đi trong năm đầu. Số lượng vẫn cứ đi xuống.

*Loại trừ.* Chỉ riêng giun tạo ra chu kì.

*Còn bỏ ngỏ.* Hai cặp là ít, nên có thể bỏ sót một ảnh hưởng cỡ trung bình.
:::

Vậy còn gì nữa? Mùa thu, các con trống đánh nhau giành đất. Khi con trống đông và tranh giành gay gắt, ít con trống non kiếm được chỗ hơn. Một nhóm nghiên cứu cấy một que nhỏ dưới da cho 123 con trống, một số que chứa hormone testosterone, một số không chứa gì. Một năm sau, những con trống nhận testosterone có số giun gấp khoảng hai lần, trung bình 2 013 so với 1 069 [@seivwright2005]. Hai nguyên nhân dính vào nhau: tranh giành mang giun đến, và giun làm chim yếu khi tranh giành. Một bài tổng quan về sau, xem lại các nghiên cứu dài năm, cũng đi đến kết luận ấy. Giun không phải là nguyên nhân bắt buộc của chu kì, và giun cùng hành vi của con trống tác động chung [@martinezpadilla2014].

Điều gì sẽ quyết định được câu hỏi? Một phép thử với bốn nghiệm thức: chỉ đổi giun, chỉ đổi sự tranh giành, đổi cả hai, hoặc không đổi gì, mỗi nghiệm thức trên vài vùng đồi. Chưa ai làm trọn vẹn. Nó sẽ lớn và chậm.

::: check chk:l1-10-worms-and-crash
Giả sử chưa ai điều trị con chim nào, và chúng ta chỉ biết điều này: ở mỗi lần sụp, chim đầy giun. Hãy đưa ra hai cách giải thích.
:::

::: check chk:l1-10-late-brake
Trong bảng, số giun cao nhất ở năm 3 còn chim ít nhất ở năm 5. Vì sao không cùng một năm?
:::

Con giun sống trong vật chủ hàng năm trời. Đối tác tiếp theo, của một cái cây, chỉ ghé vài giây, vậy mà một trang trại có thể phụ thuộc vào nó.
