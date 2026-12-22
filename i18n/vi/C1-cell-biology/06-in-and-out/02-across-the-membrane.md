---
title: Tự mình đi qua màng
source: content/C1-cell-biology/06-in-and-out/02-across-the-membrane.md
source_hash: 78ffb253
translator: agent:vi-c1-06
reviewed_by: ""
---

Không phải thứ gì cũng cần một cái cổng. Một số phân tử đi qua phần dầu ở giữa màng bằng khuếch tán, không cần protein và không cần nhiên liệu, hệt như một giọt dầu hút vào một chút mùi quanh nó. Những phân tử nào?

Quy tắc đơn giản và có hai phần. Một phân tử dễ đi qua lớp dầu khi nó nhỏ và khi nó trộn lẫn được với dầu. Oxygen và carbon dioxide đều như vậy: nhỏ, và không có điện tích để giữ chúng lại trong nước. Chúng đi qua nhanh đến mức màng gần như không cản gì chúng. Một hạt mang điện, như ion sodium hay ion chloride, thì ngược lại. Nước bám vào điện tích của nó, còn phần dầu ở giữa chẳng có gì để mời chào nó, nên nó gần như không bao giờ tự mình đi qua. Các phân tử lớn trộn lẫn được với nước, như glucose, bị chặn lại cũng vì lí do đó và vì chúng lớn.

::: figure fig:c1-06-what-crosses {fig=c1-06-what-crosses width=0.85 alt="Một màng vẽ thành hai hàng đầu lipid với phần dầu ở giữa. Bên trái, các mũi tên của oxygen, carbon dioxide và nước đi thẳng qua, nước có mũi tên mảnh hơn. Bên phải, sodium, potassium, chloride, calcium và glucose nảy bật khỏi phần dầu ở giữa. Một ion mang điện được vẽ với một lớp vỏ các phân tử nước quanh nó."}
Thứ gì tự mình lách qua lớp dầu, và thứ gì không. Các chất khí đi qua nhanh. Nước đi qua chậm. Các ion và đường bị chặn lại, vì phần dầu ở giữa đẩy ra bất cứ thứ gì có điện tích hay có một lớp áo nước.
:::

Sự phân loại này, nhờ đó một màng cho một số chất đi qua tự do và giữ các chất khác lại, chính là **tính thấm chọn lọc** của nó. Đó là điều cho phép một tế bào giữ bên trong mình khác với môi trường quanh nó. Một hàng rào cho mọi thứ đi qua sẽ chẳng giữ được gì.

## Nó đi qua nhanh đến đâu?

Để biến "nhanh" và "chậm" thành con số, hãy đo dòng chất. Đặt một nồng độ của một chất ở một bên màng cao hơn ở bên kia, thì nó khuếch tán qua để cân bằng hai bên. Dòng chất $J$ là lượng chất đi qua một mét vuông trong một giây.

::: model mod:permeation (Dòng chất qua màng) {scope="một chất đi qua lớp dầu bằng khuếch tán, với nồng độ ở mỗi bên được giữ không đổi"}
Dòng chất do hai thứ quy định: hai nồng độ cách nhau bao xa, và chất đó đi qua màng này tốt đến đâu. Gọi chênh lệch nồng độ là $\Delta c$, và gộp tất cả phần còn lại vào một con số cho chất và màng, đó là độ thấm $P_\mathrm{m}$. Khi đó
$$ J = P_\mathrm{m}\,\Delta c. $$ {#eq:flow}
Độ thấm có đơn vị của một tốc độ, mét trên mỗi giây. Một $P_\mathrm{m}$ lớn nghĩa là một chất đi qua dễ dàng.
:::

Độ thấm từ đâu mà có? Chất phải tan vào lớp dầu, đi qua nó bằng khuếch tán, rồi rời ra ở bên kia. Vậy $P_\mathrm{m}$ lớn hơn khi chất trộn với dầu tốt hơn, khi nó khuếch tán trong dầu nhanh hơn, và khi màng mỏng hơn. Một hàng rào dày hơn là một hàng rào chậm hơn, và đó là lí do màng chỉ dày hai phân tử.

Độ thấm của các màng thực trải trên một khoảng rộng khủng khiếp. Một màng dầu đơn giản cho nước đi qua nhanh gấp khoảng một nghìn triệu lần so với cho một ion sodium đi qua [@alberts2023]. Đó là con số đứng sau món rau trộn ướt. Nước có thể đi theo một chênh lệch muối qua màng trong vài phút, còn bản thân muối thì ở nguyên chỗ cũ hàng giờ. Màng không cần một cái cổng khéo léo nào để giữ muối ở ngoài. Lớp dầu làm việc đó.

::: example ex:oxygen-free (Vì sao tế bào không bao giờ thiếu oxygen ở màng)
Oxygen đi qua màng tự do đến mức màng không phải là thứ làm nó chậm lại. Với một tế bào nhỏ, lượng oxygen bên trong gần như bằng lượng oxygen ngay bên ngoài, chỉ trong một phần nhỏ của giây, vì @eq:flow cho một dòng chất lớn ngay cả với một chênh lệch $\Delta c$ nhỏ. Bước chậm chính là quãng đường dài đi qua nước để tới tế bào, điều mà Chương 2 đã tính, chứ không phải cú nhảy nhanh qua lớp dầu. Vậy tế bào điều khiển oxygen của mình bằng cách nó dùng nhanh đến đâu, chứ không phải bằng một cái cổng.
:::

Với các ion và đường thì câu chuyện ngược lại. Độ thấm của chúng qua lớp dầu gần bằng không đến mức một tế bào không thể đưa chúng vào hay ra qua lớp dầu với một tốc độ hữu dụng nào. Nếu tế bào muốn sodium ra ngoài và potassium vào trong, màng trơ sẽ không làm được. Nó cần các protein, và @sec:channels-carriers-and-pumps sẽ gặp chúng. Trước hết, hãy theo chân nước.

::: check chk:c1-06-thicker-membrane
Hai màng giống nhau về mọi mặt trừ độ dày: một màng dày gấp đôi màng kia. Màng nào có độ thấm lớn hơn, và lớn hơn khoảng bao nhiêu lần?
:::

::: check chk:c1-06-why-ions-stuck
Mỗi câu một dòng, hãy nêu hai lí do một phân tử glucose không đi qua lớp dầu, và một lí do một ion sodium không đi qua.
:::

::: check chk:c1-06-equal-sides
Phương trình @eq:flow có $\Delta c$, chứ không phải hai nồng độ riêng rẽ. Dòng chất bằng bao nhiêu khi nồng độ bằng nhau ở cả hai bên, và điều đó có nghĩa là không có phân tử nào đi qua không?
:::
