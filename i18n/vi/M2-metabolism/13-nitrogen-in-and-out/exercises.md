---
title: Bài tập
source: content/M2-metabolism/13-nitrogen-in-and-out/exercises.md
source_hash: "3593cdfd"
translator: agent:m2-ch13
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ.

::: exercise exr:m2-13-name-the-waste {level=1 kind=context}
Với mỗi con vật, hãy dự đoán chất nào trong ba chất thải mang phần lớn nitrogen của nó, và nêu lí do trong nửa câu.

1. Một con mòng biển trên vách đá.
2. Một con cá chép trong ao.
3. Một con ngựa trên đồng cỏ.
4. Một con ếch có vuốt đã sống mười năm trong bể kính.
5. Một con cá phổi đã ngủ ba tháng trong bùn khô.
:::

::: exercise exr:m2-13-add-the-ring {level=1 kind=computation}
Hãy viết năm phản ứng của @mech:m2-13-one-round, cái này dưới cái kia, dùng tên thay cho công thức.

1. Gạch bỏ mọi thứ đứng ở cả hai phía. Những chất nào rơi ra?
2. Viết tổng. Bao nhiêu ATP đi vào, và chúng đi ra dưới dạng gì?
3. Đếm các nguyên tử nitrogen ở cả hai phía, không tính những nguyên tử của ATP, ADP và AMP.
:::

::: exercise exr:m2-13-fish-sauce {level=1 kind=computation}
Nhãn của một chai nước mắm ghi 30 gam nitrogen toàn phần trong một lít.

1. Nếu tất cả đều là protein, một lít sẽ chứa bao nhiêu gam protein?
2. Trong một thìa 10 mililit có bao nhiêu nitrogen?
3. Nước mắm được làm khi các enzyme cắt protein của cá trong nhiều tháng. Hãy kể hai loại phân tử khác protein giữ một phần của lượng nitrogen này.
:::

::: exercise exr:m2-13-two-ponds {level=1 kind=computation}
Hai cái ao chứa cùng một lượng ammonia, tính cả hai dạng. Một ao có pH 7,25 và ao kia 8,25. Hãy lấy pKa là 9,25.

1. Tính phần của dạng trung hoà trong mỗi ao.
2. Ở ao nào nhiều ammonia đi vào cá hơn, và gấp khoảng bao nhiêu lần?
3. Vào một ngày nắng, thực vật thuỷ sinh lấy carbon dioxide ra khỏi nước. pH đi theo hướng nào, và điều đó có nghĩa gì với cá?
:::

::: exercise exr:m2-13-other-two {level=2 kind=data}
Hãy lấy hai thí nghiệm đầu của Krebs và Henseleit [@krebs1932]. Trong cả hai, ornithine là 1 miligam trong 100 mililit.

| | bình | thời gian | urea khi không có | urea khi có |
| --- | --- | --- | --- | --- |
| thứ nhất | 3,0 mililit | 120 phút | 11,2 | 50,0 |
| thứ hai | 1,0 mililit | 240 phút | 41,1 | 82,8 |

Urea tính bằng milimet khối khí, 22,4 cho một micromol. Ornithine có \qty{132}{g/mol}.

1. Tính lượng urea tăng thêm cho mỗi phân tử ornithine trong cả hai thí nghiệm.
2. Thí nghiệm thứ ba cho 30,4 sau 300 phút. Một người đọc nói: "Gan của con chuột thứ ba là tốt nhất." Hãy nêu một cách giải thích đơn giản hơn cho dãy 7,6, 24,5 và 30,4.
3. Bạn có nghĩ con số sẽ tăng mãi nếu ta chờ lâu hơn không? Điều gì chặn nó lại?
:::

::: exercise exr:m2-13-ammonia-for-urea {level=2 kind=data}
Krebs và Henseleit cũng đo xem bao nhiêu phân tử ammonia biến mất cho mỗi phân tử urea [@krebs1932]. Khi không thêm gì họ thấy 3,26, với nhiều ornithine 1,81, và với nhiều citrulline 1,38.

1. Chu trình dự đoán những con số nào cho ornithine và cho citrulline, nếu mỗi chất được làm thành urea và không được làm mới?
2. Với citrulline tỉ số nằm giữa 1 và 2. Giả sử một phần $f$ của urea đến từ citrulline đã thêm vào, mỗi phân tử cần một ammonia, và phần còn lại đến từ citrulline được làm mới, mỗi phân tử cần hai. Hãy tìm $f$.
3. Khi không thêm gì, hơn 2 phân tử biến mất. Phần ammonia còn lại có thể đã đi đâu? Hãy dùng @sec:ammonia-must-not-stay.
:::

::: exercise exr:m2-13-year-of-urea {level=2 kind=computation}
Sau thời gian trong bùn, con cá phổi thải ra 7,9 gam nitrogen của urea cho mỗi kilôgam cơ thể [@smith1930].

1. Đó là bao nhiêu gam urea, và bao nhiêu milimol?
2. Giả sử nó tan trong nước của cơ thể, 0,8 lít cho mỗi kilôgam. Hãy tính nồng độ.
3. Hãy so nó với 300 milimol hạt trong một lít máu của bạn. Điều gì sẽ xảy ra với nước trong cơ thể nó nếu nó được thả ngay vào ao? Urea sẽ đi theo hướng nào?
:::

::: exercise exr:m2-13-water-formula {level=2 kind=derivation}
Một phân tử chất thải có $n$ nguyên tử nitrogen và cần $z$ ion đi cùng. Nước mang $c$ mol hạt trong một lít, và nitrogen có khối lượng mol $M$.

1. Hãy chứng tỏ rằng một gam nitrogen kéo theo $V = \dfrac{1 + z}{n\,c\,M}$ lít.
2. Hãy thay số cho ammonium và cho urea với $c = 0.300$.
3. Với $n$ nào thì một chất thải không mang điện cần ít hơn 0,05 lít?
4. Vì sao công thức cho câu trả lời sai với uric acid? Giả định nào không còn đúng?
:::

::: exercise exr:m2-13-two-doors {level=2 kind=derivation}
Trong một giờ có $T$ nhóm amino tụ lại trên glutamate trong gan, và $a$ ion ammonium đến từ ruột. Toàn bộ nitrogen này thành urea, và không có gì ứ lại.

1. Bao nhiêu phân tử urea, $U$, được làm ra?
2. Bao nhiêu nhóm amino phải đi qua aspartate, và bao nhiêu qua glutamate dehydrogenase?
3. Với những giá trị nào của $a$ thì glutamate dehydrogenase phải chạy theo chiều ngược lại? Điều đó nói gì về mũi tên đôi của nó?
:::

::: exercise exr:m2-13-days-of-a-balance {level=2 kind=estimation}
Một phòng khám muốn nhận ra mức tăng 0,5 gam nitrogen mỗi ngày. Sai số của một ngày là 0,6 gam lên hoặc xuống, do ngẫu nhiên. Sai số của trung bình $n$ ngày nhỏ đi $\sqrt{n}$ lần.

1. Sau bao nhiêu ngày thì sai số của trung bình xuống dưới một nửa mức tăng?
2. Không ai thu nitrogen của mồ hôi và của tóc cắt. Giả sử nó là 0,4 gam mỗi ngày và bị quên. Nó làm gì với cân bằng, và chờ lâu hơn có giúp được không?
3. Những khoản mất bị quên luôn đẩy cân bằng theo hướng nào?
:::

::: exercise exr:m2-13-a-week-in-the-bowl {level=2 kind=estimation}
Một con cá vàng thải ra khoảng 30 miligam nitrogen mỗi ngày, phần lớn dưới dạng ammonia. Nó bơi trong một cái bể có 10 lít nước mà không ai thay. Trước hết hãy giả sử không có vi khuẩn nào sống ở đó.

1. Hãy ước tính nồng độ ammonia, cả hai dạng gộp lại, sau một tuần, tính bằng milimol cho mỗi lít.
2. Nước có pH 8,25. Bao nhiêu trong đó là dạng trung hoà?
3. Hãy so với giá trị trên của máu người khoẻ mạnh, 26 micromol trong một lít cho cả hai dạng.
4. Trong một bể đã chạy vài tháng, ammonia ở mức thấp. Ai lấy nó đi?
:::

::: exercise exr:m2-13-a-closed-egg {level=3 kind=estimation}
Một con gà con lớn lên trong ba tuần bên trong một vỏ trứng kín. Không có nước đi vào, và không có chất thải nào đi ra. Giả sử trong thời gian ấy nó đốt 1 gam protein và có 30 mililit nước cho chất thải. Hai con số này là do chúng tôi đặt ra. Với mỗi chất trong ba chất thải, hãy tính trong vỏ có gì khi kết thúc: milimol trong một lít cho các chất tan, gam chất rắn cho chất không tan. Bạn dự đoán chất nào? Rồi hãy lập kế hoạch để tìm ra điều đó với trứng thật ở những tuổi khác nhau.
:::

::: exercise exr:m2-13-slope-of-a-fast {level=3 kind=data}
Nước tiểu của L. chứa 9,87 gam nitrogen mỗi ngày trong tuần thứ nhất và 10,32 trong tuần thứ hai [@benedict1915]. Trong tuần thứ ba là 8,44, và trong tuần thứ tư là 7,80. Hãy bỏ tuần thứ nhất ra, và nói vì sao. Tìm phần giảm đi từ tuần này sang tuần khác. Từ đó dự đoán trung bình của các ngày 29 đến 31, và so với giá trị đo được là 7,44 gam. Chênh lệch nói gì về quy tắc của bạn? Không nên vẽ tiếp đường cong nào từ các số liệu này quá ngày 31. Hãy nêu một lí do về cơ thể và một lí do về phương pháp.
:::

::: exercise exr:m2-13-your-own-row {level=3 kind=data}
Hãy thêm một hàng vào bảng của @lab:m2-13-waste-and-water. Tìm một bài báo đã đo ammonia, urea và uric acid ở một con vật chưa có trong bảng: một loài dơi, một loài cá sấu, một loài ốc, một loài ếch sống trên cây. Ghi lại tên loài, số con vật, thức ăn của chúng và những gì các tác giả tính là "toàn bộ nitrogen". Hãy nói con vật sống ở đâu, và *trước khi* đọc kết quả, hãy viết ra điều mà quy tắc của bài thực hành dự đoán. Quy tắc ấy đoán đúng đến đâu?
:::

::: exercise exr:m2-13-test-for-a-cycle {level=3 kind=context}
Bạn thêm một lượng nhỏ của chất X vào một dịch tế bào, và nó làm ra sản phẩm P nhiều hơn trước rất nhiều. Trên bàn có ba ý: X là nguyên liệu của P; X là thành viên của một chu trình làm ra P; X bật một enzyme lên và không tham gia. Hãy lập kế hoạch những thí nghiệm phân biệt được ba ý ấy. Với mỗi thí nghiệm, hãy viết dự đoán của từng ý, một đối chứng, và một kết quả sẽ khiến bạn bỏ ý mà bạn thích nhất. Thí nghiệm nào của bạn đã phải chờ các nguyên tử đánh dấu?
:::
