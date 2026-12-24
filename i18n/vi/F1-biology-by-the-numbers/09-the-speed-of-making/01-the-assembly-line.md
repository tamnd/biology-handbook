---
title: Dây chuyền lắp ráp
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/01-the-assembly-line.md
source_hash: 8a38ffbf
translator: agent:f1-ch09
reviewed_by: ""
---

Một tế bào dựng các phân tử lớn của nó theo cách một nhà máy dựng một chiếc xe: một bộ phận được thêm vào một tổng thể đang lớn, lặp đi lặp lại, bởi một cỗ máy làm cùng một bước hết lần này tới lần khác. Một protein là một chuỗi amino acid, nối từng cái một bởi một ribosome. Một sợi RNA là một chuỗi nucleotide, nối từng cái một bởi một RNA polymerase. Một sợi DNA được chép theo cùng cách, bởi một DNA polymerase. Trong mỗi trường hợp, chuỗi lớn thêm một đơn phân mỗi bước, và cỗ máy mất một thời gian ngắn, gần như cố định cho mỗi bước. Đây là một dây chuyền lắp ráp, và như mọi dây chuyền lắp ráp, nó có một tốc độ.

**Tốc độ tổng hợp** là tốc độ của một dây chuyền như vậy: số đơn phân mà một cỗ máy thêm vào một chuỗi đang lớn mỗi giây. Đặt cho nó kí hiệu $k$. Một ribosome có một tốc độ tổng hợp tính bằng amino acid mỗi giây, một polymerase tính bằng nucleotide mỗi giây. Tốc độ là một tính chất bạn có thể đo, và một khi có nó, phần còn lại là số học. Nếu một chuỗi dài $N$ đơn phân và cỗ máy thêm $k$ đơn phân mỗi giây, thời gian để dựng cả chuỗi là chiều dài chia cho tốc độ:
$$ t = \frac{N}{k}. $$ {#eq:f1-09-build-time}

Một dòng đó là động cơ của chương. Mọi thứ khác là tìm $k$ đúng cho một cỗ máy, $N$ đúng cho một công việc, và đọc đáp số với một khoảng trung thực. Ý tưởng giống như bất kỳ tốc độ nào bạn gặp trong đời sống hằng ngày. Một người đánh máy gõ 5 phím mỗi giây đánh một thông điệp 500 chữ trong 100 giây. Một thợ xây đặt 60 viên gạch mỗi giờ dựng một bức tường 600 viên trong 10 giờ. Các cỗ máy của tế bào nhanh hơn và nhỏ hơn, nhưng phép tính vẫn là một phép tính ấy.

::: figure fig:f1-09-assembly-line {fig=f1-09-assembly-line width=0.85 alt="Một dây chuyền lắp ráp đơn vẽ như một đường ray. Một cỗ máy ngồi trên đường ray và thêm các hạt vuông vào một chuỗi đang lớn kéo dài phía sau nó về bên trái, trong khi một khuôn dài mảnh chạy dưới đường ray về bên phải, vẫn còn phải đọc. Phía trên cỗ máy một nhãn ghi nó thêm k đơn phân mỗi giây. Dưới đường ray một công thức ghi thời gian bằng chiều dài trên tốc độ, t bằng N trên k. Một ghi chú làm mẫu ngắn bên cạnh ghi N bằng 300 đơn phân, k bằng 20 mỗi giây, nên t bằng 15 giây. Bức tranh cho thấy thời gian dựng là chiều dài chuỗi chia cho tốc độ của cỗ máy."}
Một dây chuyền lắp ráp. Cỗ máy đọc một khuôn và thêm đơn phân vào một chuỗi đang lớn ở tốc độ $k$. Thời gian để hoàn thành một chuỗi $N$ đơn phân là $t = N/k$, chiều dài chia cho tốc độ. Ghi chú làm mẫu dùng một ribosome dựng một protein 300 amino acid ở 20 amino acid mỗi giây, ra 15 giây.
:::

Hai điều khiến các dây chuyền của tế bào đáng cả một chương. Điều thứ nhất là các tốc độ khác nhau rất nhiều từ cỗ máy này sang cỗ máy khác, hơn một hệ số mười, và sự khác biệt không phải vô ích: chúng định hình điều một tế bào có thể làm trong một thời gian cho trước. Điều thứ hai là các chuỗi dài. Một protein là hàng trăm đơn phân, một RNA thông tin là hàng nghìn, và hệ gene là hàng triệu. Một tốc độ nhỏ nhân một chiều dài khổng lồ có thể cho một thời gian tính bằng giây, phút hay giờ, và một tế bào sống chết bởi đó là cái nào. Vậy kế hoạch đơn giản. Học ba tốc độ, rồi nhân.

Trước khi đến tế bào, hãy đo một tốc độ tổng hợp bằng chính tay bạn. Ý tưởng về một tốc độ mỗi người làm, và về một thời gian dựng là chiều dài chia cho tốc độ ấy, trở nên sống động khi chính bạn là cỗ máy.

::: lab lab:f1-09-threading-beads (Bạn xâu hạt nhanh thế nào?) {kind=home kit=kitchen hazard=1 minutes=30 replicates=3 control="xâu cùng một số hạt lần thứ hai và kiểm tra hai thời gian khớp nhau trong vòng vài giây" people=none}
*Câu hỏi.* Bạn xâu được bao nhiêu hạt vào một sợi dây mỗi giây, và bạn nên mất bao lâu để xâu một chuỗi dài định sẵn?

*Dự đoán của bạn.* Trước khi đo, hãy đoán tốc độ của chính bạn tính bằng hạt mỗi giây, rồi dùng @eq:f1-09-build-time để dự đoán một chuỗi 100 hạt sẽ mất bao lâu. Hãy viết cả hai ra.

::: safety
Chỉ có một nguy hiểm nhỏ. Hạt và một cây kim là một rủi ro nghẹt thở và sắc nhọn cho một trẻ nhỏ, nên một người lớn xâu hộ cho một trẻ dưới sáu tuổi, và không ai cho một hạt vào miệng. Không thứ gì ở đây để ăn.
:::

*Bạn cần.* Một đống ít nhất 120 hạt có lỗ, một dây giày hay một sợi dây cứng (một cây kim đầu tù giúp ích), một đồng hồ hay một điện thoại có bấm giờ, và giấy.

*Các bước.*

1. Bày 100 hạt ở nơi bạn với tới được. Bấm đồng hồ và xâu hạt vào dây từng cái một cho đến khi cả 100 hạt đã lên. Dừng đồng hồ. Viết thời gian tính bằng giây.
2. Tốc độ tổng hợp của bạn là số hạt xâu được chia cho thời gian: $k = 100 / t$ hạt mỗi giây.
3. Lặp lại toàn bộ lượt chạy ba lần, nghỉ giữa các lượt, và lấy tốc độ thấp nhất và cao nhất làm một khoảng.
4. Giờ hãy dự đoán, với @eq:f1-09-build-time, một chuỗi 250 hạt sẽ mất bao lâu ở tốc độ trung bình của bạn. Hãy xâu 250 hạt và kiểm tra dự đoán với đồng hồ.

*Phân tích.* Hầu hết mọi người xâu khoảng một hạt mỗi giây, nên 100 hạt mất một đến hai phút. Tốc độ của bạn chậm hơn một ribosome một hệ số lớn, mà đó là điểm mấu chốt: ribosome thêm khoảng 20 amino acid mỗi giây, nhanh gấp khoảng hai mươi lần tốc độ của bạn, và nó không bao giờ mệt. Ba thời gian của bạn cho một khoảng trung thực, không phải một con số chính xác duy nhất, đúng như một tốc độ tế bào đo được.

*Điều gì có thể sai.* Nếu các hạt rối hay lỗ nhỏ thì bạn mất thời gian tìm và việc xâu chậm lại, nên hãy bày hạt ra trước. Nếu bạn đếm cả hạt đầu hay đếm sai đống hạt, thì tốc độ lệch, nên hãy đếm đống hạt trước khi bắt đầu. Một lượt chạy đơn thì không đủ, bởi tốc độ của bạn đổi khi bạn vào guồng rồi mệt dần; độ trải qua các lượt mới là kết quả thật.

*Tiếp theo.* Hãy xâu cùng một người bạn thành một hàng, mỗi người lần lượt thêm hạt vào cùng một sợi dây, và đo tốc độ của hàng. Một hàng bốn người có xâu nhanh gấp bốn lần không, hay việc chuyền dây dọc hàng tốn thời gian? Một tế bào chạy nhiều ribosome trên một RNA thông tin cùng lúc chính vì lí do này.
:::

Hàng hạt cũng cho thấy nửa sau của chương ở dạng thu nhỏ. Một người xâu thì chậm, nhưng một trăm người xâu cùng lúc hoàn thành một trăm chuỗi trong thời gian một người xâu xong một chuỗi. Một tế bào đối mặt cùng một lựa chọn. Nó không thể bắt một ribosome chạy nhanh hơn tốc độ cố định của nó, nên để dựng protein nhanh nó chạy nhiều ribosome cùng lúc. Nó cần bao nhiêu là câu hỏi của @sec:building-a-cell. Trước hết, cỗ máy đơn.

::: check chk:f1-09-what-is-rate
Bằng lời của chính bạn, một tốc độ tổng hợp là gì, và bạn sẽ cho tốc độ của một ribosome và tốc độ của một DNA polymerase bằng đơn vị nào?
:::

::: check chk:f1-09-build-time
Một cỗ máy thêm đơn phân ở tốc độ $k$ vào một chuỗi dài $N$. Hãy viết thời gian để dựng chuỗi, và dùng nó để tìm thời gian cho một RNA 600 nucleotide dựng ở 60 nucleotide mỗi giây.
:::
