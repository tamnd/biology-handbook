---
title: Bạn ném khung vuông vào đâu
source: content/L5-field-biology/12-a-fair-sample/01-where-do-you-throw-the-square.md
source_hash: "c15c39ce"
translator: agent:l5-ch12
reviewed_by: ""
---

Những bông hoa trên bãi cỏ là cúc Anh, *Bellis perennis*, và chúng mọc thành từng đám. Người ném đứng ở giữa một cạnh dài, và một khung vuông nhẹ bằng dây thép bay được khoảng 6 m. @fig:l5-12-hand-and-numbers đặt mười ô vuông được ném cạnh mười ô vuông được đặt bằng số.

::: figure fig:l5-12-hand-and-numbers {fig=l5-12-hand-and-numbers width=1 alt="Hai sơ đồ của cùng một bãi cỏ, dài 30 m và sâu 20 m, với bốn đám cúc Anh gần các góc. Phần a, ném bằng tay: mười ô vuông nằm sát quanh một người ở giữa mép dưới, không ô nào trúng một bông cúc. Phần b, đặt bằng số: mười ô vuông nằm rải khắp bãi cỏ, và hai ô có cúc."}
Mười ô vuông trên một bãi cỏ, ví dụ với số liệu tự đặt. Chấm đen là người ném, các chấm trắng là cúc Anh. Các ô vuông được vẽ rộng gấp đôi thật.
:::

::: example ex:l5-12-reach-of-a-throw (Một lần ném với tới bao nhiêu phần bãi cỏ?)
*Trong tầm ném.* Người ném đứng ở mép, nên tầm với là nửa một hình tròn bán kính 6 m: $0.5 \times 3.14 \times 6 \times 6 = 56.5$ mét vuông.

*Tỉ lệ.* Bãi cỏ có $30 \times 20 = 600$ mét vuông, và $56.5 / 600 = 0.094$. Hơn chín phần mười bãi cỏ không thể trúng được. Với một bông cúc ở đầu xa, cơ hội được đếm bằng không, dù người ném làm gì với đôi mắt của mình.
:::

Nếu bạn đi quanh và ném từ nhiều chỗ, thì bạn vẫn là người chọn chỗ. Tập F4 gọi tên cái rắc rối này và cách chữa. Trong một [[random-sample>|mẫu ngẫu nhiên]], sự ngẫu nhiên làm việc chọn, và mỗi phần của mặt đất có một cơ hội đã biết để được rút. Nếu cách chọn nghiêng về một phía, thì mẫu có [[sampling-bias>|thiên lệch lấy mẫu]], và thêm nhiều ô vuông cùng kiểu không xóa được nó.

## Con người có chọn ngẫu nhiên được không?

Điều này đã được thử, tuy là trên màn hình chứ không phải trên bãi cỏ.

::: evidence ev:l5-12-raindrops (Người ta không đặt các chấm một cách ngẫu nhiên)
*Câu hỏi.* Con người có chọn được những chỗ ngẫu nhiên khi được yêu cầu không?

*Phương pháp.* Ronald Hübner đề nghị 83 người đánh dấu nơi một giọt mưa rơi xuống một hình vuông trống, ở một chỗ ngẫu nhiên. Mỗi người đặt mười chấm.

*Đối chứng.* Các chấm trước bị giấu đi, nên không ai xếp được thành hình. Một máy tính cũng đặt các chấm, và cả hai bộ qua cùng một phép kiểm tra tính ngẫu nhiên.

*Kết quả.* Các chấm của máy tính qua được phép kiểm tra, các chấm của con người thì không. Trong 830 chấm có 463 chấm nằm ở nửa trên. Các chấm dồn vào gần tâm và trên các đường chéo, và ít chấm đến gần mép [@hubner2022].

*Loại trừ.* Rằng muốn ngẫu nhiên là đủ.

*Còn bỏ ngỏ.* Chúng tôi không tìm thấy phép thử nào như thế với khung vuông ném trên cỏ.
:::

Những chỗ chọn bằng mắt không cho phép nói gì về cả vùng đất, trừ khi dựa vào những giả định không kiểm tra được [@smith2017b].

## Hai thước dây và hai con số

Hãy lấy việc chọn khỏi tay bạn và giao nó cho các con số, như @fig:l5-12-random-strip cho thấy.

::: mechanism mech:l5-12-place-a-square (Sự ngẫu nhiên đặt một ô vuông)
1. *Trải hai thước dây.* Chúng gặp nhau ở một góc của khu đất và chạy dọc hai cạnh của nó. Dây thắt nút cũng dùng được.
2. *Rút hai con số.* Một số cho thước dài và một số cho thước ngắn. Hãy rút mọi cặp số ở nhà, trước khi bạn thấy khu đất.
3. *Đi tới đó.* Đi tới điểm nơi hai con số gặp nhau.
4. *Đặt ô vuông và đếm.* Lần nào cũng đặt cùng một góc của ô vuông vào điểm ấy, ở đây là góc xa cả hai thước dây nhất. Nếu bên trong không có gì, hãy ghi 0.

::: figure fig:l5-12-random-strip {fig=l5-12-random-strip width=1 alt="Bốn phần trên một hàng. Phần a: thước dây chạy dọc mép dưới và mép trái của một khu đất. Phần b: hai cặp xúc xắc, bên dưới là số 7 và số 4. Phần c: các đường nét đứt dẫn từ số 7 trên thước dưới và số 4 trên thước trái đến một điểm. Phần d: một ô vuông nằm với góc trên bên phải ở điểm ấy, bên trong có hai cây."}
Bốn bước đặt một ô vuông. Ô vuông được vẽ to hơn thật.
:::
:::

Các con số có thể đến từ điện thoại, từ một bảng số hay từ xúc xắc. Hai lần ném theo thứ tự cho 36 con số.

::: example ex:l5-12-two-throws (Một con số từ 1 đến 36)
*Quy tắc.* Lấy lần ném thứ nhất trừ một, rồi nhân sáu. Cộng thêm lần ném thứ hai.

*Con số thứ nhất.* Hai lần ném ra 2 và 1: $(2 - 1) \times 6 + 1 = 7$. Đi 7 m dọc thước dài.

*Con số thứ hai.* Hai lần ném ra 1 và 4: $(1 - 1) \times 6 + 4 = 4$. Đi lên 4 m theo thước ngắn.

*Quá lớn?* Nếu ra 31 trở lên, hãy ném lại cả hai lần.
:::

Đừng cộng hai con xúc xắc với nhau. Tổng 7 có sáu cách để ra, còn tổng 2 chỉ có một.

## Những quy tắc có trước chuyến đi

Một số điểm sẽ rơi vào ao hay vào lối đi. Hãy đặt quy tắc ở nhà: "Lối đi và ao không thuộc bãi cỏ; nếu góc ô vuông rơi vào đó, hãy rút một cặp số mới."

Đừng đẩy ô vuông sang bên vì nó nằm "không đẹp". Và đừng bỏ một ô vuông trống, vì chính các ô trống báo rằng phần lớn bãi cỏ không có cúc.

Nếu một điểm nằm ở chỗ nước sâu, trên sườn dốc, trong một tổ ong hay sau hàng rào, hãy bỏ nó và ghi lại rằng bạn đã bỏ. Khi đó kết quả của bạn nói về phần đất mà bạn tới được.

## Mười phút

Hãy vẽ một hình vuông lên giấy và đặt vào đó mười chấm bằng tay, như giọt mưa rơi. Bây giờ chia nó thành 6 nhân 6 ô, và đặt mười dấu chéo bằng xúc xắc, một lần ném cho cột và một lần cho hàng. Có bao nhiêu chấm và bao nhiêu dấu chéo nằm ở vòng ngoài? Vòng ngoài có 20 trong 36 ô, nên trong mười dấu ngẫu nhiên bạn chờ đợi năm đến sáu dấu ở đó, xê dịch hai hoặc ba.

::: check chk:l5-12-pretty-spot
Một điểm rút được nằm trên đất trống, cách một đám cỏ ba lá đẹp một bước chân. "Đất trống thì chẳng ai học được gì", một học sinh nói và dời ô vuông đi. Điều gì xảy ra với độ che phủ trung bình của cỏ ba lá nếu lần nào họ cũng làm thế?
:::

::: check chk:l5-12-zero
Mười ô vuông cho các số đếm 0, 0, 5, 0, 1, 0, 0, 3, 0, 1. Trung bình là bao nhiêu, và nếu không có các ô trống thì nó là bao nhiêu?
:::

Ô vuông nằm ở nơi các con số đặt nó. Một bông cúc mọc nửa trong nửa ngoài sợi dây thép. Có tính nó không?
