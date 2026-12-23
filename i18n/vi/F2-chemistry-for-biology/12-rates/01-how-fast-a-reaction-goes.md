---
title: Phản ứng chạy nhanh đến đâu
source: content/F2-chemistry-for-biology/12-rates/01-how-fast-a-reaction-goes.md
source_hash: 044113b1
translator: agent:f2-ch12
reviewed_by: ""
---

Để nói về tốc độ bạn phải nói trước xem mình hiểu nó là gì. Tốc độ của một chiếc xe là quãng đường nó đi được trong mỗi giây. Tốc độ của một phản ứng cũng gần như vậy: nó là lượng phản ứng xảy ra trong mỗi giây. Bạn đo lượng đó bằng sự thay đổi của một số lượng. Khi một phản ứng chạy, các chất phản ứng bị dùng hết và các sản phẩm tích lên, nên nồng độ của bất kỳ chất nào cũng thay đổi theo thời gian. Tốc độ là mức nhanh chậm mà nồng độ ấy thay đổi.

::: definition def:f2-12-reaction-rate (Tốc độ phản ứng) {lean="none: a term of chemistry, not a statement of mathematics"}
**Tốc độ phản ứng** là sự thay đổi nồng độ của một chất phản ứng hay một sản phẩm, chia cho thời gian trong đó sự thay đổi xảy ra. Với một chất phản ứng A bị dùng hết trong một thời gian $\Delta t$,
$$ \text{rate} = -\frac{\Delta [\mathrm{A}]}{\Delta t}, $$
trong đó $[\mathrm{A}]$ là nồng độ của A. Dấu trừ làm cho tốc độ dương, vì một chất phản ứng giảm xuống khi phản ứng chạy. Nồng độ tính theo mol/L và thời gian theo giây, nên một tốc độ tính theo mol/L trên mỗi giây, viết là mol/(L s).
:::

Dấu ngoặc vuông là cách viết tắt quen thuộc cho một nồng độ: $[\mathrm{A}]$ nghĩa là nồng độ của A theo mol/L, dựng trên [[concentration]] từ Chương 7. Với một sản phẩm, vốn tích lên, bạn bỏ dấu trừ, vì sản phẩm tăng. Nếu bạn theo một chất phản ứng thì bạn được cùng con số với một dấu nói rằng nó đang đi xuống; nếu bạn theo một sản phẩm thì bạn được nó đang đi lên.

::: example ex:f2-12-average-rate (Một tốc độ trung bình từ hai lần đọc)
Một chất phản ứng khởi đầu ở \qty{0.100}{mol/L}. Sau \qty{40}{s} nồng độ của nó đã rơi xuống \qty{0.060}{mol/L}. Tốc độ trung bình trong khoảng thời gian đó là
$$ \text{rate} = -\frac{\qty{0.060}{mol/L} - \qty{0.100}{mol/L}}{\qty{40}{s}} = \frac{\qty{0.040}{mol/L}}{\qty{40}{s}} = \qty{0.0010}{mol/(L.s)}. $$
Vậy trung bình nồng độ rơi \qty{0.001}{mol/L} trong mỗi giây. Đây là một trung bình trên bốn mươi giây, không phải tốc độ tại một thời điểm nào đó.
:::

## Tốc độ thay đổi khi phản ứng chạy

Quan sát kỹ một phản ứng thì bạn thấy nó nhanh nhất lúc đầu và chậm lại khi chạy. @fig:f2-12-rate-curve cho thấy vì sao. Vẽ nồng độ của một chất phản ứng theo thời gian thì bạn được một đường cong rơi dốc lúc đầu rồi sau đó thoải ra. Đường càng dốc thì phản ứng càng nhanh. Vì đường thoải ra, phản ứng chậm lại. Lý do thì giản dị: khi chất phản ứng bị dùng hết, còn lại ít hơn để phản ứng, nên mỗi giây có ít phản ứng xảy ra hơn. Một phản ứng khởi đầu nhanh thì kết thúc chậm.

::: figure fig:f2-12-rate-curve {fig=f2-12-rate-curve width=0.85 alt="Một đường cong nồng độ của một chất phản ứng theo thời gian. Trục đứng là nồng độ theo mol trên lít, trục ngang là thời gian theo giây. Đường cong khởi đầu cao ở bên trái và rơi, dốc lúc đầu rồi sau đó thoải hơn, bằng dần về một giá trị thấp. Một đường tiếp tuyến thẳng chạm vào đường cong ở chỗ khởi đầu, nơi nó dốc; một tiếp tuyến thứ hai, thoải hơn, chạm vào nó muộn hơn. Một ghi chú nói độ dốc của tiếp tuyến là tốc độ tại thời điểm đó, nên tốc độ lớn lúc đầu và nhỏ về sau."}
Nồng độ của một chất phản ứng rơi theo thời gian. Phản ứng nhanh ở chỗ đường cong dốc và chậm ở chỗ nó thoải. Tốc độ tại một thời điểm là độ dốc của tiếp tuyến với đường cong ở thời điểm ấy, vẽ ở đây lúc khởi đầu và tại một thời điểm muộn hơn. Tiếp tuyến ở chỗ khởi đầu là dốc nhất, nên phản ứng nhanh nhất lúc khởi đầu.
:::

Vì tốc độ cứ thay đổi, một tốc độ trung bình đơn lẻ che giấu nhiều điều. Tốc độ hữu ích là tốc độ tại một thời điểm, độ dốc của tiếp tuyến với đường cong ở thời điểm ấy. Lúc khởi đầu, trước khi chất phản ứng rơi nhiều, tiếp tuyến là dốc nhất, và độ dốc của nó là tốc độ ban đầu. Tốc độ ban đầu là tốc độ gọn ghẽ nhất để đo, vì lúc khởi đầu bạn biết chính xác có bao nhiêu mỗi chất phản ứng. Phần lớn công việc trong chương này dùng tốc độ ban đầu.

::: estimate est:f2-12-initial-rate (Tốc độ ban đầu từ lần đọc đầu tiên)
Một cách nhanh để tới tốc độ ban đầu là đo một thay đổi nhỏ gần chỗ khởi đầu, nơi đường cong còn gần thẳng. Lấy phản ứng của @ex:f2-12-average-rate nhưng đọc nó sau chỉ \qty{5}{s}, khi nó đã rơi từ \qty{0.100}{mol/L} xuống \qty{0.093}{mol/L}:
$$ \text{rate} \approx \frac{\qty{0.100}{mol/L} - \qty{0.093}{mol/L}}{\qty{5}{s}} = \qty{0.0014}{mol/(L.s)}. $$
Giá trị này lớn hơn mức trung bình \qty{0.0010}{mol/(L.s)} trên bốn mươi giây, đúng như lẽ ra: phản ứng nhanh hơn lúc khởi đầu so với về sau. Khoảng thời gian đầu càng ngắn, giá trị này càng gần độ dốc ban đầu thật.
:::

## Theo dõi một tốc độ tại nhà

Bạn có thể thấy một tốc độ, và thấy nó chậm lại, bằng những thứ an toàn trong bếp. Men khô chứa một enzyme, catalase, phân giải hydrogen peroxide thành nước và oxygen. Oxygen thoát ra thành bọt, và phản ứng càng nhanh thì bọt càng dâng nhanh. Đây là phòng lab trung tâm của chương, và bạn có thể trở lại nó ở mỗi chặng.

::: lab lab:f2-12-peroxide-yeast (Sự sủi bọt của men trong peroxide) {kind=home kit=kitchen adult=true hazard=2 minutes=30 replicates=3 control="peroxide with no yeast added, which should barely fizz" people=none}
Bạn cần hydrogen peroxide 3 per cent mua ở hiệu thuốc, men nở khô, nước ấm, một chiếc cốc cao hẹp hay một chai trong suốt, và một cái thước. Hãy đeo kính bảo hộ. Trộn một thìa cà phê men vào một ít nước ấm và để yên mười phút. Rót một độ sâu đã đo của peroxide vào cốc, thêm hỗn hợp men, và bấm giờ. Bọt dâng lên; đọc độ cao của nó mỗi mười giây và ghi lại. Độ cao của bọt theo thời gian là đường cong nồng độ theo thời gian của bạn lộn ngược lại: nó leo nhanh lúc đầu rồi chậm lại, vì peroxide bị dùng hết. Làm ba lần. Rồi lặp lại với peroxide pha loãng đi một nửa, và lại một phần tư, và so sánh các tốc độ đầu. Bạn sẽ thấy tốc độ đầu rơi xuống khi peroxide bị pha loãng, đó là chủ đề của @sec:the-rate-law.

::: safety
Chỉ dùng peroxide 3 per cent, nồng độ bán cho da; peroxide mạnh hơn gây bỏng và không dành cho dùng tại nhà. Hãy đeo kính bảo hộ, vì bọt có thể bắn. Giữ bình mở, đừng bao giờ bịt kín, để oxygen thoát ra tự do. Đừng uống bất kỳ phần nào của nó. Đừng bao giờ trộn peroxide với bất kỳ sản phẩm tẩy rửa nào khác. Rửa tay và rửa cốc sau khi làm.
:::
:::

::: check chk:f2-12-sign
Một phản ứng tạo ra một chất khí. Bạn theo dõi lượng của chất khí, một sản phẩm, khi nó tích lên theo thời gian. Tốc độ viết bằng sự thay đổi của chất khí có mang một dấu trừ hay không? Nói vì sao.
:::

::: check chk:f2-12-why-slows
Một phản ứng với một chất phản ứng khởi đầu nhanh và chậm lại khi nó chạy, không có thay đổi nhiệt độ. Hãy nêu lý do trong một câu.
:::

::: check chk:f2-12-initial-best
Vì sao tốc độ ban đầu, ở chỗ khởi đầu, là tốc độ dễ nối với các lượng bạn đưa vào nhất?
:::
