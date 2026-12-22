---
title: Các điểm kiểm soát
source: content/C1-cell-biology/13-one-cell-becomes-two/05-the-checkpoints.md
source_hash: 725f70ee
translator: agent:vi-c1-13
reviewed_by: ""
---

Chu kì chạy theo một thứ tự cố định, và thứ tự phải được giữ ngay cả khi có gì đó trục trặc. Một tế bào không được sao DNA của nó hai lần, không được cố tách trước khi bản sao xong, và, trên hết, không được kéo các nhiễm sắc thể của nó tách nhau trước khi mọi cái được bắt từ cả hai phía. Tế bào giữ chính mình lại ở vài điểm cho tới khi bước trước thật sự xong. Một điểm như vậy là **điểm kiểm soát chu kì tế bào**: một chỗ trong vòng nơi tế bào kiểm tra rằng một điều kiện được thỏa, và chờ ở đó cho tới khi điều kiện được thỏa.

Có ba điểm kiểm soát chính, trình bày ở @fig:checkpoints-map.

- Ở điểm kiểm soát G1, gần cuối G1, tế bào hỏi liệu nó có đủ lớn không, liệu DNA của nó có nguyên vẹn không, và liệu môi trường quanh nó có thuận cho phân chia không. Nếu không, nó chờ ở G1, đôi khi suốt đời của tế bào. Đây là điểm mà phần lớn tế bào của bạn đã dừng lại.
- Ở điểm kiểm soát G2, tế bào hỏi liệu toàn bộ DNA của nó đã được sao chưa, một lần và đầy đủ, và liệu có phần nào bị hỏng không. Nếu một bản sao chưa trọn hoặc bị gãy, tế bào chờ ở G2 và cố vá nó trước nguyên phân.
- Ở [[spindle-checkpoint>|điểm kiểm soát thoi]], trong nguyên phân, tế bào hỏi liệu mọi nhiễm sắc thể có bị thoi bắt từ cả hai cực không. Cho tới khi cái cuối cùng được bám, nó không bắt đầu kì sau.

::: figure fig:checkpoints-map {fig=c1-13-checkpoints-map width=0.75 alt="Đồng hồ chu kì tế bào từ mục 2, với ba cổng vẽ trên vòng. Một cổng gần cuối G1 ghi điểm kiểm soát G1, liệu nó đủ lớn chưa và DNA có lành không. Một cổng ở cuối G2 ghi điểm kiểm soát G2, liệu toàn bộ DNA đã sao và nguyên vẹn chưa. Một cổng bên trong M, giữa kì giữa và kì sau, ghi điểm kiểm soát thoi, liệu mọi nhiễm sắc thể đã bị bắt từ cả hai phía chưa. Mỗi cổng có một biển dừng được nhấc lên khi điều kiện được thỏa."}
Ba điểm kiểm soát chính trên vòng. Mỗi điểm là một cổng đóng cho tới khi điều kiện của nó được thỏa. Điểm kiểm soát thoi nằm giữa kì giữa và kì sau: nó giữ việc cắt chất keo chị em cho tới khi nhiễm sắc thể cuối cùng được bám.
:::

Điểm kiểm soát thoi là cái bạn có thể thấy trực tiếp nhất, nên ta xem làm sao ta biết nó là thật. Câu hỏi sắc bén: liệu một nhiễm sắc thể duy nhất chưa được bắt có giữ cả tế bào lại không, hay tế bào tách theo một bộ đếm giờ và liều bỏ lại một nhiễm sắc thể?

::: evidence ev:one-kinetochore (Một nhiễm sắc thể chưa bám có thể giữ cả tế bào lại không?)
*Câu hỏi.* Một tế bào trong nguyên phân đã xếp hàng mọi nhiễm sắc thể trừ một cái, cái này vẫn chỉ bị một cực bắt. Tế bào có chờ nhiễm sắc thể đó không, và nếu có, nó đang chờ gì?

*Phương pháp.* Conly Rieder và các cộng sự quay các tế bào đang phân chia của một dòng thận chuột túi, PtK1, dòng này có ít và lớn nhiễm sắc thể nên dễ theo. Họ đo thời gian từ khoảnh khắc nhiễm sắc thể cuối cùng được bắt hoàn toàn tới lúc bắt đầu kì sau. Rồi, trong các tế bào có một nhiễm sắc thể duy nhất vẫn chỉ bám vào một cực, họ dùng một tia laser mảnh để phá thể động chưa bám của nhiễm sắc thể đó, phần bám duy nhất còn thiếu.

*Đối chứng.* Các tế bào trong đó nhiễm sắc thể đơn độc được để yên, và tự nó bám, làm phần so sánh. Các tế bào trong đó tia laser được nhắm gần nhưng không vào thể động cho thấy rằng chính tia laser không ép sự tách.

*Kết quả.* Một tế bào có dù chỉ một nhiễm sắc thể bị bắt chỉ từ một phía không bắt đầu kì sau; nó chờ. Một khi nhiễm sắc thể cuối cùng được bắt hoàn toàn, kì sau bắt đầu khoảng \qty{20}{min} sau, một độ trễ cố định. Khi tia laser phá thể động đơn độc chưa bám, sao cho không còn thể động chưa bám nào, tế bào bắt đầu kì sau khoảng \qty{20}{min} sau, như thể sự bám đã trọn vẹn [@rieder1995]. Trong nghiên cứu đồng hành, thời gian từ lần bám cuối cùng tới kì sau là ổn định, và sự chờ tăng theo mức độ bất cứ thể động nào ở lâu chưa bám [@rieder1994].

*Loại trừ.* Nó loại bỏ một tế bào tách theo một bộ đếm giờ cố định bất kể các nhiễm sắc thể. Nó loại bỏ việc mỗi nhiễm sắc thể tự kích sự tách của riêng nó. Một thể động chưa bám duy nhất gửi một tín hiệu chờ giữ cả tế bào.

*Còn bỏ ngỏ.* Thí nghiệm không cho thấy các phân tử mang tín hiệu chờ, cũng không cho thấy lần bám cuối cùng tắt nó ra sao. Những điều đó là chủ đề của Tập C5.
:::

Vậy tế bào có chờ, và dự đoán thứ hai có câu trả lời của nó: một tế bào chưa bắt được mọi nhiễm sắc thể nên chờ, vì tách đúng giờ sẽ gửi sai số nhiễm sắc thể tới các tế bào mới, và một tế bào với số sai thường chết hoặc lớn lên mất kiểm soát. Điểm kiểm soát thoi là sự canh giữ của tế bào chống lại đúng điều này.

Các động cơ đẩy vòng tiến tới, và các phân tử mở và đóng các cổng này, được dựng từ các protein gọi là [[cyclin>|cyclin]] và các bạn đồng hành của chúng. Chúng làm việc ra sao, và điều gì xảy ra khi một điểm kiểm soát thất bại và một tế bào phân chia mất kiểm soát, là câu chuyện của Tập C5. Với chương này ý tưởng là đủ: chu kì không chạy mù, mà dừng ở mỗi cổng cho tới khi bước trước xong.

::: check chk:cut-glue-early
Giả sử một thuốc cắt chất keo giữa các chị em khi một nhiễm sắc thể vẫn chỉ bị một cực bắt. Điểm kiểm soát thoi không thể chặn nó. Điều gì sai với hai tế bào mới?
:::

::: check chk:why-g2-check
Vì sao việc tế bào kiểm tra ở điểm kiểm soát G2 rằng toàn bộ DNA của nó đã được sao, trước khi nó vào nguyên phân, lại quan trọng? Điều gì có thể xảy ra nếu nó bỏ qua lần kiểm tra này?
:::
