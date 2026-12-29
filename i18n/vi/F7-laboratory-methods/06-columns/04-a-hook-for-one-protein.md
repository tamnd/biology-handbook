---
title: Cái móc cho một protein
source: content/F7-laboratory-methods/06-columns/04-a-hook-for-one-protein.md
source_hash: "1dd5e65c"
translator: agent:f7-ch06
reviewed_by: ""
---

Một tấm lưới trần thả xuống hồ kéo lên cá, rong và một chiếc giày cũ. Với một loại mồi, phần lớn sinh vật trong hồ chẳng bận tâm. Điện tích và kích thước giống tấm lưới, vì hàng nghìn protein của một tế bào cùng có chúng. Nhưng chỉ ít protein giữ được một phân tử nhỏ nhất định trong hốc của mình.

Tập M1 đã kể một protein giữ bạn ghép chặt đến đâu, bằng một con số, [[dissociation-constant>|hằng số phân li]]. Bây giờ bạn ghép ấy được buộc vào một hạt.

## Cánh tay giữa hạt và móc

Năm 1968, Pedro Cuatrecasas, Meir Wilchek và Christian Anfinsen câu các enzyme tiêu hoá theo cách này [@cuatrecasas1968]. Một trong số đó là chymotrypsin, enzyme cắt chuỗi protein ở phía sau các vòng lớn. Một mẩu protein sẽ là miếng mồi tồi, vì enzyme cắt nó rồi buông ra. Vì vậy họ lấy một phân tử nhỏ là ảnh trong gương của một mẩu mà enzyme cắt được. Enzyme nhận nó vào hốc và không cắt nổi.

Bước tiếp theo quyết định thành công. Khi phân tử nhỏ được buộc thẳng vào hạt, enzyme bám rất kém. Cái hốc nằm bên trong enzyme, và hạt đứng chắn lối. Khi có một cánh tay gồm vài nguyên tử carbon giữa hạt và mồi, enzyme ở lại [@kasai2014].

::: definition def:f7-06-affinity (Sắc ký ái lực) {lean="none: a term of laboratory work"}
**Sắc ký ái lực** tách các phân tử trên những hạt mang bạn ghép của một protein hay của một họ protein nhỏ. Bạn ghép được buộc vào hạt gọi là phối tử, ở đây là cái móc. Protein ở lại nhờ chính vị trí gắn của nó, và rời đi khi sự gắn ấy chấm dứt.
:::

@fig:f7-06-hook cho thấy ba màn của một lần chạy như thế.

::: mechanism mech:f7-06-hook (Nạp mẫu, rửa, giải phóng)
1. *Nạp mẫu.* Toàn bộ hỗn hợp chảy qua các hạt, không vội vã. Protein có cái hốc tìm thấy các móc và ở lại.
2. *Rửa.* Dung dịch đệm sạch chảy qua. Những protein kẹt giữa các hạt, hoặc bám yếu, giờ rời đi. Máy dò cho thấy một đỉnh cao đầu tiên rồi một đường phẳng.
3. *Giải phóng.* Các móc tự do được thêm vào chất lỏng. Một protein vừa buông ra trong khoảnh khắc sẽ gặp một móc tự do trước khi tìm lại được một móc trên hạt, và dòng chảy mang nó đi. Thay đổi pH hay lượng muối cũng có thể chấm dứt sự bám giữ.

::: figure fig:f7-06-hook {fig=f7-06-hook width=1 alt="Ba khung, mỗi khung có một hạt với ba cánh tay, đầu mỗi cánh tay có một cái móc đen nhỏ. Khung 1, nạp mẫu: các protein màu lục có hốc đậu trên hai cái móc, và những khối xám trôi qua. Khung 2, rửa: các khối xám rời đi, và các protein lục ở lại. Khung 3, giải phóng: nhiều móc tự do ở trong chất lỏng, và một protein lục rời đi với một móc tự do trong hốc."}
Cái móc cho một protein. Hạt, các cánh tay và các protein không được vẽ theo cùng một tỉ lệ.
:::
:::

## Phải bám chặt đến đâu?

Một protein trên những hạt như thế buông ra, đi một quãng ngắn, rồi lại bị bắt: vẫn là cuộc đua có nhiều chặng dừng nhỏ. Phần thời gian nó ở trong chất lỏng quyết định nó đi nhanh đến đâu. Từ Tập M1: khi bạn ghép tự do có nồng độ $L$, tỉ số giữa protein đã gắn và protein tự do là $L/K_\mathrm{d}$. Vậy protein tự do trong phần $1/(1 + L/K_\mathrm{d})$ của thời gian. Một protein tự do một nửa thời gian cần gấp đôi chất lỏng để đi hết cột. Nói chung nó cần gấp $1 + L/K_\mathrm{d}$ lần so với một protein không bao giờ dừng.

::: example ex:f7-06-how-tight (Ba mức bám trên cùng những cái móc, với số đặt ra)
Một cột mang các móc ở nồng độ 1 mmol/L mà protein với tới được.

*Bám yếu.* Với $K_\mathrm{d} = \qty{10}{mmol/L}$, thừa số là $1 + 1/10 = 1.1$. Protein ra gần như cùng lúc với những protein không gắn. Miếng mồi vô ích.

*Bám vừa.* Với $K_\mathrm{d} = \qty{0.01}{mmol/L}$, thừa số là $1 + 1/0.01 = 101$. Trong lúc bạn rửa bằng 20 lần thể tích chất lỏng của cột, protein vẫn ở lại.

*Bám chặt.* Với $K_\mathrm{d} = \qty{1}{nmol/L}$, tức 0,000001 mmol/L, thừa số vào khoảng 1 000 000. Rửa bao nhiêu cũng không lấy nó ra được. Phải làm cho nó buông.

*Điều cần nhớ.* Số lượng móc quan trọng không kém độ bám chặt.
:::

Vai trò của đối thủ cũng theo quy tắc ấy mà ra. Nếu các móc tự do lấp đầy phần lớn các hốc, một protein hiếm khi tìm được móc trên hạt. Nó trông như bám hạt yếu hơn, dù không liên kết nào thay đổi.

::: evidence ev:f7-06-hook-1968 (Có phải cái hốc giữ không?)
*Câu hỏi.* Một enzyme ở lại trên những hạt mang một phân tử nhỏ. Cái hốc của nó giữ phân tử ấy, hay protein dính vào hạt theo một cách nào khác?

*Phương pháp.* Ba nhà hoá học cho chymotrypsin chạy qua những hạt mang mồi [@cuatrecasas1968].

*Đối chứng.* Cùng enzyme ấy, nhưng cái hốc đã bị một nhóm nhỏ bịt lại từ trước. Nó có cùng kích thước và điện tích gần như nhau.

*Kết quả.* Enzyme còn hoạt động ở lại. Enzyme bị bịt hốc chảy thẳng qua.

*Loại trừ.* Ý cho rằng enzyme dính vì điện tích hay vì bề mặt nói chung. Enzyme bị bịt hốc cũng có những thứ ấy.

*Còn bỏ ngỏ.* Liệu những protein *khác* của một dịch chiết có giữ miếng mồi hay không.
:::

Đây là đối chứng cần tìm trong mọi bài báo có một cái móc. Hoặc protein mất hốc, hoặc hạt mất móc. Thiếu cả hai, câu "nó gắn phối tử" không được cái cột ủng hộ chút nào.

Chúng tôi biết các chi tiết của năm 1968 qua những bài viết về sau, vì không mở được chính bài báo gốc. Một bài tổng quan của Kenichi Kasai gọi nó là điểm khởi đầu của sắc ký ái lực [@kasai2014].

::: check chk:f7-06-which-control
Một bài báo cho thấy protein P ở lại trên những hạt mang một chất màu và rời đi khi có muối. Các tác giả viết: "P gắn chất màu ở trung tâm hoạt động của nó." Hãy nêu tên đối chứng còn thiếu.
:::
