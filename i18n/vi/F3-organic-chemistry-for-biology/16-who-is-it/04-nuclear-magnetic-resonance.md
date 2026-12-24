---
title: Cộng hưởng từ hạt nhân
source: content/F3-organic-chemistry-for-biology/16-who-is-it/04-nuclear-magnetic-resonance.md
source_hash: 85236093
translator: agent:f3-ch16
reviewed_by: ""
---

Câu hỏi thứ ba là sâu nhất: khung carbon là gì? Khối lượng và ánh sáng hồng ngoại thu hẹp phạm vi, nhưng chúng không vẽ ra khung. Cộng hưởng từ hạt nhân thì có. Nó nhìn các nguyên tử hydrogen từng xóm một, đếm chúng, và báo ai ngồi cạnh ai. Từ những báo cáo ấy bạn có thể vẽ khung. Năm 1946 hai nhóm, một ở Harvard và một ở Stanford, lần đầu thấy các hạt nhân trả lời một từ trường trong vật chất khối [@purcell1946] [@bloch1946]. Phương pháp họ mở ra nay là cây thước đo cấu trúc tinh tế nhất của nhà hoá học, và cùng vật lý ấy quét một cơ thể người.

## Một hạt nhân trả lời từ trường nó cảm nhận

Hạt nhân của một nguyên tử hydrogen, một proton đơn độc, cư xử như một nam châm tí hon. Đặt phân tử trong một từ trường mạnh và mỗi proton xếp cùng chiều hoặc ngược chiều với từ trường. Một xung sóng radio lật các proton, và khi chúng lắng về chỗ cũ chúng phát ra một tín hiệu ở một tần số do từ trường chúng cảm nhận quy định. Đây là điểm làm phương pháp hoạt động: một proton không cảm nhận trọn vẹn từ trường bên ngoài, vì các electron quanh nó che chắn nó một chút. Một proton gần một nguyên tử nghèo electron, như một oxygen, được che chắn ít hơn và trả lời ở một chỗ; một proton trên một mạch carbon trơn được che chắn nhiều hơn và trả lời ở một chỗ khác. Vậy tần số báo xóm giềng của mỗi proton.

::: definition def:f3-16-nmr (Cộng hưởng từ hạt nhân) {lean="none: a term of chemistry, not a statement of mathematics"}
**Cộng hưởng từ hạt nhân**, viết là NMR, đọc các hydrogen của một phân tử trong một từ trường mạnh. Mỗi hạt nhân hoạt động như một nam châm nhỏ và trả lời một xung radio ở một tần số do từ trường nó cảm nhận quy định, tần số ấy phụ thuộc các nguyên tử quanh nó. Phổ vẽ tín hiệu theo tần số đó. Từ số lượng, vị trí, diện tích và sự tách vạch của các đỉnh, NMR đếm các hydrogen và cho biết cái nào ngồi cạnh cái nào, nên nó vẽ khung carbon.
:::

Phổ mang bốn lần đọc, và cùng nhau chúng vẽ khung. Số tín hiệu riêng, vị trí của mỗi tín hiệu, diện tích dưới mỗi tín hiệu, và sự tách vạch của mỗi tín hiệu. Hãy xét lần lượt trên ethanol, có phổ là @fig:f3-16-nmr-spectrum.

## Bốn lần đọc vẽ nên khung

Số tín hiệu đếm các loại hydrogen. Mỗi tín hiệu là một tập hydrogen trong cùng một xóm. Ethanol, $\mathrm{CH_3CH_2OH}$, cho thấy ba tín hiệu, vì nó có ba loại hydrogen: ba trên $\mathrm{CH_3}$, hai trên $\mathrm{CH_2}$, và một trên $\mathrm{OH}$.

Vị trí của mỗi tín hiệu là độ dịch chuyển hoá học của nó. Nó được đo bằng phần triệu, viết là ppm, từ một mốc đặt ở không, và nó báo xóm giềng.

::: definition def:f3-16-chemical-shift (Độ dịch chuyển hoá học) {lean="none: a term of chemistry, not a statement of mathematics"}
**Độ dịch chuyển hoá học** là vị trí của một tín hiệu trên thang NMR, bằng phần triệu (ppm) từ một mốc ở không. Một hydrogen gần một nguyên tử nghèo electron, như một oxygen, được che chắn ít hơn và nằm ở độ dịch cao hơn, xa hơn về bên trái; một hydrogen trên một mạch carbon trơn nằm ở độ dịch thấp, gần 1 ppm. Độ dịch chuyển hoá học đọc xóm giềng của mỗi loại hydrogen.
:::

Trong ethanol $\mathrm{CH_3}$ nằm thấp, gần 1,2 ppm, vì nó là một đầu mạch trơn. $\mathrm{CH_2}$ nằm cao hơn, gần 3,7 ppm, vì nó cạnh oxygen nghèo electron. $\mathrm{OH}$ cho một tín hiệu có độ dịch thay đổi [@mcmurry2023]. Vậy độ dịch đã nói những hydrogen nào gần oxygen và những cái nào không.

Diện tích dưới mỗi tín hiệu đếm các hydrogen trong xóm ấy. Máy báo các diện tích thành một tập bậc thang hoặc con số, và các diện tích nằm theo tỉ lệ số đếm hydrogen. Trong ethanol ba tín hiệu có các diện tích theo tỉ lệ 3 trên 2 trên 1, khớp với ba hydrogen trên $\mathrm{CH_3}$, hai trên $\mathrm{CH_2}$ và một trên $\mathrm{OH}$. Số đếm hydrogen trong mỗi nhóm là một lần đọc trực tiếp.

## Sự tách vạch đếm các hàng xóm

Lần đọc thứ tư là phong phú nhất. Một tín hiệu thường không phải một vạch mà là một cụm vạch sát nhau, và số vạch đếm các hydrogen trên carbon hàng xóm. Một tập hydrogen có $n$ hydrogen trên carbon kế bên bị tách thành $n+1$ vạch. Đây là quy tắc $n+1$, và nó đến từ các từ trường nhỏ của các proton hàng xóm, các từ trường ấy cộng vào hoặc trừ khỏi từ trường bên ngoài theo vài cách cố định. @fig:f3-16-nmr-splitting vẽ quy tắc cho ethanol.

Trong ethanol $\mathrm{CH_3}$ có $\mathrm{CH_2}$ làm hàng xóm, với hai hydrogen, nên $\mathrm{CH_3}$ bị tách thành $2+1=3$ vạch, một bộ ba vạch. $\mathrm{CH_2}$ có $\mathrm{CH_3}$ làm hàng xóm, với ba hydrogen, nên $\mathrm{CH_2}$ bị tách thành $3+1=4$ vạch, một bộ bốn vạch. Một bộ ba vạch cạnh một bộ bốn vạch là dấu hiệu của một nhóm ethyl, $\mathrm{CH_3CH_2}$, gắn vào một thứ khác, và các nhà hoá học đọc nó chỉ bằng một cái liếc.

::: figure fig:f3-16-nmr-spectrum {fig=f3-16-nmr-spectrum width=0.95 alt="Một phổ cộng hưởng từ hạt nhân trên một trục ghi phần triệu, chạy từ khoảng 5 bên trái xuống 0 bên phải, với một đường mốc ở 0 ghi là TMS. Ba tín hiệu đứng lên từ đường nền. Một bộ bốn vạch gần 3,7 ghi là CH2, cạnh oxygen, diện tích 2. Một vạch đơn gần 2,5 ghi là OH, diện tích 1. Một bộ ba vạch gần 1,2 ghi là CH3, diện tích 3. Dưới mỗi tín hiệu một bậc nhỏ cho thấy diện tích của nó, theo tỉ lệ 2 trên 1 trên 3. Một lời chú thích ghi ba tín hiệu: CH2 là một bộ bốn vạch, CH3 một bộ ba vạch, và các diện tích đếm các hydrogen."}
Phổ NMR của ethanol, một minh hoạ đã dựng với các độ dịch và sự tách vạch từ phổ chuẩn [@mcmurry2023]. Ba tín hiệu, nên ba loại hydrogen. $\mathrm{CH_2}$ gần 3,7 ppm là một bộ bốn vạch, bị tách bởi ba hydrogen của $\mathrm{CH_3}$; $\mathrm{CH_3}$ gần 1,2 ppm là một bộ ba vạch, bị tách bởi hai của $\mathrm{CH_2}$. Các diện tích là 2 trên 1 trên 3.
:::

::: figure fig:f3-16-nmr-splitting {fig=f3-16-nmr-splitting width=0.9 alt="Một bức tranh về quy tắc n cộng 1 trên khung ethanol. Bên trái, cấu trúc CH3-CH2-OH với một mũi tên từ nhóm CH2 sang nhóm CH3 và ngược lại. Bên phải, hai kết quả. CH3 nhìn hàng xóm của nó là CH2, có 2 hydrogen, nên nó bị tách thành 2 cộng 1 bằng 3 vạch, vẽ thành một bộ ba vạch. CH2 nhìn hàng xóm của nó là CH3, có 3 hydrogen, nên nó bị tách thành 3 cộng 1 bằng 4 vạch, vẽ thành một bộ bốn vạch. Một lời chú thích ghi một tập hydrogen bị tách thành nhiều hơn một vạch so với số hydrogen trên carbon kế bên."}
Quy tắc $n+1$ trên ethanol. Một tập hydrogen bị tách thành nhiều hơn một vạch so với số hydrogen trên carbon hàng xóm. $\mathrm{CH_3}$, cạnh hai hydrogen, là một bộ ba vạch; $\mathrm{CH_2}$, cạnh ba, là một bộ bốn vạch. Sự tách vạch đếm các hàng xóm và nhờ đó nối các carbon thành một mạch.
:::

Ghép bốn lần đọc lại và khung hiện ra. Ba loại hydrogen; một loại gần oxygen; các số đếm 3, 2 và 1; và một bộ ba vạch cạnh một bộ bốn vạch đánh dấu một nhóm ethyl. Đó là một $\mathrm{CH_3}$ gắn với một $\mathrm{CH_2}$ gắn với một oxygen mang hydrogen riêng của nó: ethanol. NMR đã vẽ ra khung mà khối lượng và ánh sáng hồng ngoại chỉ mới gợi ý.

## Carbon cũng trả lời

Hydrogen không phải hạt nhân duy nhất trả lời. Hạt nhân carbon-13 cũng trả lời, và một phổ carbon-13 cho thấy một tín hiệu cho mỗi loại carbon, nên nó đếm các carbon trực tiếp. Các tín hiệu yếu, vì chỉ khoảng 1,1 trong 100 carbon là carbon-13, nhưng một máy hiện đại gom chúng lại. Với một nhà hoá học, phổ hydrogen và phổ carbon cùng nhau là công cụ đơn mạnh nhất cho một cấu trúc, đó là lý do NMR trả lời câu hỏi sâu nhất.

::: check chk:f3-16-signals
Một phổ NMR của một phân tử cho thấy ba tín hiệu. Số tín hiệu đếm cái gì?
:::

::: check chk:f3-16-shift
Một tín hiệu nằm gần 3,7 ppm và một tín hiệu khác gần 1,2 ppm. Tập hydrogen nào nằm gần một oxygen nghèo electron hơn, và làm sao bạn biết?
:::

::: check chk:f3-16-splitting
Một tập hydrogen hiện thành một bộ ba vạch, ba vạch. Bao nhiêu hydrogen nằm trên carbon hàng xóm, và theo quy tắc nào?
:::
