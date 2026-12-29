---
title: Mất một carbon, được hai NADPH
source: content/M2-metabolism/10-the-other-path-for-sugar/02-a-carbon-lost-and-two-nadph.md
source_hash: "dc3a741f"
translator: agent:m2-ch10
reviewed_by: ""
---

Hồng cầu không có [[mitochondrion>|ti thể]]. Chúng không có chu trình Krebs, và mười bước của đường phân không giải phóng carbon dioxide. Bây giờ hãy cho hồng cầu một ít glucose có carbon phóng xạ ở vị trí 1, và thu khí ở phía trên. Carbon dioxide phóng xạ bay ra [@segal1961].

Vậy phải có một con đường khác, và nó phải cắt carbon 1 ra.

::: definition def:m2-10-pentose-phosphate-pathway (Con đường pentose phosphate) {lean="none: a term of biochemistry, not a statement of mathematics"}
**Con đường pentose phosphate** là một con đường chuyển hoá trong bào tương bắt đầu từ glucose 6-phosphate. Phần thứ nhất oxi hoá phân tử đường và cho hai NADPH, một carbon dioxide và một phân tử đường phosphate có năm carbon. Phần thứ hai biến các phân tử đường phosphate năm carbon thành các phân tử đường phosphate sáu và ba carbon, và ngược lại.
:::

Một phân tử đường có năm carbon là một pentose, và con đường có tên từ đó. Sách cũ viết "hexose monophosphate shunt".

## Phần thứ nhất trong bốn bước

Con đường bắt đầu ở một ngã rẽ. Glucose 6-phosphate, sản phẩm của bước đầu tiên của [[glycolysis|đường phân]], có thể đi tiếp tới fructose 6-phosphate, hoặc có thể gặp G6PD. Trong @fig:m2-10-carbon-one-leaves, hãy để mắt tới carbon 1.

::: mechanism mech:m2-10-carbon-one-leaves (Carbon 1 rời đi thành carbon dioxide)
1. *Hydride thứ nhất.* Glucose 6-phosphate nằm trong G6PD ở dạng vòng. Carbon 1 có một hydrogen. Nó sang NADP dưới dạng một [[hydride-transfer|hydride]], và NADPH thứ nhất đã đầy. Carbon 1 bây giờ có một liên kết đôi với oxygen. Vòng vẫn còn khép.
2. *Nước mở vòng.* Một enzyme thứ hai cho nước vào. Carbon 1 thành một nhóm acid, $\mathrm{COO^-}$, và phân tử là một chuỗi, 6-phosphogluconate.
3. *Hydride thứ hai, và carbon 1 đi.* Một enzyme thứ ba lấy một hydride khỏi carbon 3, và NADPH thứ hai đã đầy. Carbon 3 bây giờ có một liên kết đôi với oxygen, cách nhóm acid hai vị trí. Trong một phân tử như thế, liên kết với nhóm acid dễ đứt, và carbon 1 rời đi thành carbon dioxide. Phần còn lại là ribulose 5-phosphate, có năm carbon.
4. *Một lần dời, hoặc một lần lật.* Một enzyme dời oxygen có liên kết đôi tới đầu chuỗi và tạo ribose 5-phosphate, đường của RNA. Một enzyme khác xoay một nhóm hydroxyl sang phía bên kia và tạo xylulose 5-phosphate. Cả hai bước đi được cả hai chiều.

::: figure fig:m2-10-carbon-one-leaves {fig=m2-10-carbon-one-leaves width=1 alt="Bốn khung từ trái sang phải, với những đĩa tròn cho các carbon từ 1 tới 6 và một đĩa nhỏ P cho phosphate. Một: một vòng glucose 6-phosphate; một hydrogen đi từ carbon 1 tới một hình vuông, NADPH. Hai: nước mở vòng thành một chuỗi, 6-phosphogluconate. Ba: hình vuông thứ hai được làm đầy, và carbon 1 rời đi thành carbon dioxide. Bốn: một chuỗi năm carbon với mũi tên đôi tới ribose 5-phosphate và tới xylulose 5-phosphate."}
Phần thứ nhất của con đường. Các carbon giữ số mà chúng có trong glucose. Mũi tên liền chỉ những bước đi một chiều trong tế bào, mũi tên đôi chỉ những bước đi cả hai chiều. Không theo tỉ lệ.
:::
:::

Viết trong một dòng, với các phân tử như ở pH 7:

$$ \text{glucose 6-phosphate} + 2\,\mathrm{NADP^+} + \mathrm{H_2O} \rightarrow \text{ribulose 5-phosphate} + \mathrm{CO_2} + 2\,\mathrm{NADPH} + 2\,\mathrm{H^+} $$ {#eq:m2-10-first-part}

Phần thứ nhất đi một chiều trong tế bào [@stincone2015]. Bước có nước gần như không chạy ngược, và carbon dioxide trôi đi mất. Không có gì đẩy carbon ấy trở lại chuỗi.

Số electron cũng khớp. Theo cách đếm của Chương 3, glucose cho được 24. Phân tử đường năm carbon có 20, carbon dioxide không có electron nào, và hai NADPH giữ 4 electron còn lại.

## Phép thử với hai vị trí đánh dấu

Người ta đã tìm ra những tế bào nào dùng con đường này bằng cách nào? Họ dùng một khác biệt giữa carbon 1 và carbon 6.

Trong đường phân, phân tử đường bị cắt ở giữa, và hai nửa trở thành cùng một thứ. Carbon 1 và carbon 6 đều kết thúc ở nhóm methyl của pyruvate. Trong các mô có ti thể, cả hai về sau đều ra thành carbon dioxide. Trên con đường pentose phosphate, carbon 1 rời đi ở bước thứ ba, còn carbon 6 ở lại (@fig:m2-10-label-test (a)).

::: evidence ev:m2-10-two-labels (Glucose đã đi con đường nào?)
*Câu hỏi.* Một mô có gửi một phần glucose của nó xuống một con đường cắt bỏ carbon 1 không?

*Phương pháp.* Lấy hai phần glucose. Một phần có carbon phóng xạ ở vị trí 1, phần kia ở vị trí 6. Cho chúng vào hai mẫu của cùng một mô, và thu carbon dioxide. Ben Bloom, Marjorie Stetten và DeWitt Stetten làm thế với các mô của chuột cống năm 1953 [@bloom1953]. Stanton Segal, Mones Berman và Alberta Blair làm với người năm 1961. Ba người nam và một người nữ, từ 18 tới 21 tuổi, được truyền phân tử đường ấy vào tĩnh mạch, và hơi thở của họ được thu trong năm giờ [@segal1961].

*Đối chứng.* Glucose đánh dấu ở carbon 6. Nếu chỉ có đường phân và chu trình Krebs, hai loại dấu phải ra với cùng tốc độ.

*Kết quả.* Ở cả bốn người, dấu của carbon 1 ra nhiều hơn dấu của carbon 6, vào mọi thời điểm. Sau một giờ, trung bình là 4,3 phần trăm so với 2,8 phần trăm của liều đã truyền, và sau năm giờ là 37 phần trăm so với 32 phần trăm [@segal1961].

*Loại trừ.* Nó loại trừ việc mọi glucose đều đi xuống mười bước của đường phân.

*Còn bỏ ngỏ.* Tỉ số của hai con số không phải là phần của con đường. Với một mô hình của cả cơ thể, các tác giả tính được phần ấy là khoảng 8 phần trăm khi nghỉ, trong khoảng từ 7 tới 12 phần trăm.
:::

::: figure fig:m2-10-label-test {fig=m2-10-label-test width=1 alt="Khung a: glucose với sáu đĩa tròn. Theo đường phân, carbon 1 và carbon 6 đều kết thúc ở nhóm methyl của pyruvate. Theo con đường pentose phosphate, carbon 1 rời đi ngay thành carbon dioxide. Khung b: đồ thị phần trăm chất đánh dấu trong hơi thở trong năm giờ. Đường của carbon 1 lên tới 46 phần trăm và nằm trên đường của carbon 6, đường này lên tới 39 phần trăm."}
Phép thử với hai vị trí đánh dấu. (a) Logic của nó. (b) Một trong bốn người của năm 1961, với dấu ở carbon 1 và, trong một lần thử thứ hai, ở carbon 6 [@segal1961].
:::

Hãy đọc các đường trong (b) từ trái sang phải. Khoảng cách mở ra sớm, vì carbon 1 có lối ra ngắn. Sau một giờ tỉ số là $5.7/3.7 = 1.54$. Về sau, dấu của carbon 6 đuổi kịp nhờ chu trình Krebs, và sau năm giờ tỉ số là $45.7/38.9 = 1.17$. Phần của con đường không giảm nhiều đến thế trong bốn giờ. Vậy một bài báo cho biết tỉ số cũng phải cho biết thời gian.

## Ai dùng con đường này

Các tác giả của năm 1961 gom lại những gì người khác đã tìm thấy ở từng mô.

| Mô | Phần glucose đi con đường này |
| --- | --- |
| Tuyến sữa của chuột cống đang nuôi con | 40 tới 60 phần trăm |
| Cũng tuyến ấy, sau khi con đã cai sữa | 0 |
| Cơ hoành, một cơ của chuột cống | 0 |
| Hồng cầu người | 11 phần trăm |

Sữa chứa nhiều chất béo, và để dựng chất béo cần có NADPH (Chương 12). Cơ thì làm việc và dựng ít chất béo. Đây là những giá trị cũ, và số không có nghĩa là "quá ít để thấy" [@segal1961]. Nhưng hình mẫu ấy vẫn đứng vững. Con đường rộng ở nơi tế bào xây dựng, và ở nơi nó có peroxide phải dọn đi.

::: check chk:m2-10-label-two
Giả sử glucose được đánh dấu ở carbon 2. Phần thứ nhất của con đường có giải phóng nó thành carbon dioxide không?
:::
