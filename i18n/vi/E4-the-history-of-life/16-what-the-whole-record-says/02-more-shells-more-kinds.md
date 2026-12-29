---
title: Nhiều vỏ hơn, nhiều loại hơn
source: content/E4-the-history-of-life/16-what-the-whole-record-says/02-more-shells-more-kinds.md
source_hash: "a7564af8"
translator: agent:e4-ch16
reviewed_by: ""
---

Hai người bạn đi dọc cùng một bãi biển sau cùng một con nước. Một người lật 20 cái vỏ, ghi lại các loại rồi đặt chúng về chỗ cũ. Người kia làm y như thế với 200 cái. Buổi tối họ so với nhau. Người thứ nhất thấy mười loại, người thứ hai thấy hai mươi ba loại. Bãi nào giàu hơn? Chỉ có một bãi biển thôi mà.

Với hai người bạn và một bãi biển thì chẳng ai mắc bẫy. Với kỉ Silur và kỉ Neogen thì dễ mắc hơn. Vậy ta hãy tìm xem một số đếm lớn lên ra sao khi không có gì thay đổi ngoài số mẫu.

## Một vùng biển có bốn loại

Hãy lấy trường hợp nhỏ nhất. Một vùng biển có bốn loại vỏ, và các con số là bịa ra. Một nửa số vỏ thuộc loại 1, 30 phần trăm thuộc loại 2, 15 phần trăm thuộc loại 3 và 5 phần trăm thuộc loại 4. Bạn rút một cái vỏ, ghi lại, trả nó về rồi khuấy lên. Sau hai lần rút, bạn thấy bao nhiêu loại?

Hãy xét từng loại một. Trong một lần rút, bạn bỏ lỡ loại 4 với xác suất 0,95. Bạn bỏ lỡ nó cả hai lần với xác suất $0.95 \times 0.95 = 0.9025$. Vậy bạn thấy nó ít nhất một lần với xác suất $1 - 0.9025 = 0.0975$. Bảng dưới đây làm như thế với ba loại còn lại.

| Loại | Xác suất trong một lần rút | Xác suất bỏ lỡ cả hai lần | Xác suất thấy nó |
| --- | --- | --- | --- |
| 1 | 0,50 | 0,2500 | 0,7500 |
| 2 | 0,30 | 0,4900 | 0,5100 |
| 3 | 0,15 | 0,7225 | 0,2775 |
| 4 | 0,05 | 0,9025 | 0,0975 |

Hãy cộng cột cuối: 1,635. Đó là số loại trung bình trong hai lần rút. Tổng này đúng, vì mỗi loại thêm một vào số đếm của bạn nếu nó xuất hiện, và không thêm gì nếu không. Hãy làm như vậy với nhiều lần rút hơn, và số trung bình lớn dần.

| Số lần rút | 1 | 2 | 5 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số loại trung bình | 1,00 | 1,64 | 2,58 | 3,18 | 3,60 | 3,92 | 3,99 |

Số đếm leo nhanh, rồi chậm lại, và nhích dần tới 4. Suốt thời gian ấy vùng biển vẫn có bốn loại.

Bây giờ dùng chữ cái. Gọi $S$ là số loại trong vùng biển, $n$ là số lần rút, và $p_i$ là xác suất để một lần rút cho loại $i$.

::: proposition prop:e4-16-more-draws-more-kinds (Rút nhiều hơn, thấy nhiều loại hơn)
Một thế giới có $S$ loại, và một lần rút cho loại $i$ với xác suất $p_i$, một số từ 0 đến 1. Các lần rút độc lập với nhau. Khi ấy số loại trung bình tìm được trong $n$ lần rút là
$$ \sum_{i=1}^{S} \bigl( 1 - (1 - p_i)^n \bigr). $$
Nó không bao giờ giảm khi $n$ tăng, và không bao giờ lớn hơn $S$.
:::

::: proof
Hãy nhìn một loại $i$. Một lần rút bỏ lỡ nó với xác suất $1 - p_i$. Các lần rút độc lập, nên cả $n$ lần đều bỏ lỡ nó với xác suất $(1 - p_i)^n$. Nó được tìm thấy ít nhất một lần với xác suất $1 - (1 - p_i)^n$.

Cho loại $i$ tính 1 nếu được tìm thấy và 0 nếu không. Trung bình của số tính này là xác suất tìm thấy nó. Số loại tìm được là tổng của các số tính ấy, và trung bình của một tổng là tổng của các trung bình. Từ đó có công thức.

Thêm một lần rút là nhân $(1 - p_i)^n$ với $1 - p_i$, một số từ 0 đến 1. Vậy xác suất bỏ lỡ loại $i$ không bao giờ tăng, và không số hạng nào của tổng giảm. Mỗi số hạng nhiều nhất là 1 và có $S$ số hạng, nên tổng không bao giờ lớn hơn $S$.
:::

Phép chứng minh kiểm tra phần tính toán chứ không kiểm tra đá. Một cuộc khai quật không phải là một bát vỏ sò: các mẫu đi thành cụm, một lớp đá có khi chỉ cho một nơi sống, và người ta hay nhặt những gì to. Công thức nói số mẫu làm được gì khi không có điều nào khác góp phần.

@fig:e4-16-draws cho thấy một vùng biển có 24 loại, gần với biển thật hơn: ít loại thường gặp và nhiều loại hiếm.

::: figure fig:e4-16-draws {fig=e4-16-draws width=1 alt="Bốn ô với cùng một vùng biển có 24 loại vỏ, vẽ thành 24 chỗ trong một lưới. Sau 10 mẫu có 7 chỗ có hình, sau 40 mẫu là 15, sau 160 mẫu là 23, và sau 640 mẫu là cả 24."}
Một vùng biển, bốn lần lấy mẫu. Chỗ có hình là loại đã tìm thấy, chỗ trống là loại bị bỏ lỡ. Máy tính rút các mẫu ngẫu nhiên theo những tỉ lệ bịa ra; loại thường gặp nhất chiếm 26,5 phần trăm số vỏ, loại hiếm nhất 1,1 phần trăm. Kết quả này là mô phỏng.
:::

Từ ô (a) đến ô (d), số loại tăng từ 7 lên 24. Ai tưởng bốn ô là bốn kỉ sẽ viết rằng độ đa dạng tăng hơn ba lần. Công thức cho số trung bình của những lần lấy mẫu như vậy: 6,8, 15,1, 22,7 và 24,0.

## Cách chữa: cùng một số lần rút

Nếu những mẫu không bằng nhau dẫn ta đi lạc thì hãy lấy những mẫu bằng nhau. Người bạn có 200 cái vỏ nhắm mắt nhặt ra 20 cái rồi đếm lại. Bây giờ cả hai số đếm đều công bằng.

::: definition def:e4-16-equal-size (Lấy mẫu cùng cỡ) {concept=sampling-standardisation lean="none: a rule for comparing collections"}
**Lấy mẫu cùng cỡ** nghĩa là: trước khi so số loại trong hai bộ sưu tập, hãy lấy từ mỗi bộ một phần ngẫu nhiên có cùng số mẫu, rồi so số loại trong hai phần ấy.
:::

Bạn không cần xúc xắc. Công thức cho ngay số trung bình, với $p_i$ là tỉ lệ số mẫu mà loại $i$ chiếm trong bộ sưu tập. Các nhà sinh thái học dùng đúng bước này cho thực vật và động vật đang sống, dưới cái tên [[rarefaction>|phép làm thưa mẫu]].

Nó có luôn xếp vùng biển giàu hơn lên trước không? Hãy thử nó trước khi tin nó. Biển A có 20 loại, mọi loại đều thường gặp như nhau. Biển B có 25 loại, nhưng một loại chiếm 52 phần trăm số vỏ còn 24 loại kia mỗi loại 2 phần trăm.

| Số lần rút ở mỗi biển | A (20 loại) | B (25 loại) |
| --- | --- | --- |
| 20 | 12,8 | 9,0 |
| 50 | 18,5 | 16,3 |
| 200 | 20,0 | 24,6 |

Với 20 hay 50 lần rút, vùng biển nghèo hơn trông giàu hơn. Ở biển B, phần lớn các lần rút lại đem về đúng một loại vỏ. Vậy những mẫu cùng cỡ so hai điều cùng một lúc: có bao nhiêu loại, và các mẫu trải đều trên các loại đến đâu. Một phép đếm công bằng cần những mẫu cùng cỡ mà cũng phải lớn.

::: simulation sim:e4-16-sampling-curve (Hai thế giới và hai bộ sưu tập) {sim=sampling-curve}
Chương trình `sampling-curve` rút hoá thạch từ hai thế giới không thay đổi. Thế giới A có 150 loại, thế giới B có 60 loại. Ở mỗi thế giới, một ít loại thì phổ biến và nhiều loại thì hiếm. Mọi con số đều tự đặt ra. Chương trình ghi số đếm vào `sims/E4/sampling-curve/out/`. Trong 100 hoá thạch đầu tiên của thế giới A có 47 loại, trong 200 có 74 loại và trong 1 000 có 137 loại. Thế giới A lúc nào cũng có 150 loại, chỉ có mẫu là lớn lên. Số loại trung bình là tổng của $1 - (1 - p_i)^n$ trên mọi loại. Tổng ấy cho 46,3; 70,2 và 133,0. Bây giờ hãy so sánh hai bộ sưu tập, 100 hoá thạch từ A và 1 000 từ B. Số đếm thô là 47 và 60 loại, nên thế giới nghèo hơn lại có vẻ giàu hơn. Nếu lấy từ mỗi bên 100 hoá thạch thì số đếm là 47 và 43, đúng thứ tự. Trong 2 000 lần lặp lại, số đếm thô đúng 0 lần, còn các mẫu bằng nhau đúng 1 977 lần.

*Điều nó bỏ qua.* Hoá thạch thật đi thành nhóm, và một lớp đá cho nhiều hoá thạch của cùng một ít loại. Một cơ thể mềm không để lại hoá thạch thì không có mặt trong 150 loại ấy. Chương trình biết số loại thật. Với quá khứ thật thì không ai biết.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./E4/sampling-curve -fossils-a 10 -fossils-b 100`. Các mẫu bằng nhau chỉ gồm 10 hoá thạch là quá nhỏ: chúng chỉ đúng trong 1 070 trên 2 000 lần lặp lại. Sau đó hãy chạy với `-uneven-a 2 -uneven-b 0`. Khi ấy một ít loại chiếm phần lớn hoá thạch của thế giới A, còn mọi loại của thế giới B đều phổ biến như nhau. Trước hết hãy nói các mẫu bằng nhau có còn tìm ra thế giới giàu hơn không.
:::

::: check chk:e4-16-two-beaches
Một bộ sưu tập có 300 mẫu thuộc 40 loại, một bộ khác có 3 000 mẫu thuộc 60 loại. Bạn có nói được nơi nào giàu hơn không? Tiếp theo bạn sẽ làm gì?
:::

Với công cụ này, ta quay lại cái tủ và đếm mười hai ngăn kéo lần thứ hai.
