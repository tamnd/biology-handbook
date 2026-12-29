---
title: Chuỗi hô hấp
source: content/M2-metabolism/07-the-respiratory-chain/index.md
source_hash: "2af97a0e"
translator: agent:m2-ch07
reviewed_by: ""
---

::: figure fig:m2-07-opening-plate {fig=m2-07-opening-plate width=1 alt="Một nếp gấp của màng trong được cắt ngang, vẽ đúng tỉ lệ. Trên màng phía trên, từ trái sang phải là phức hệ I, một chữ L lớn có cánh tay chĩa lên vào chất nền, rồi tới các phức hệ II, III và IV nhỏ hơn. Những chấm đỏ, tức các nhóm mang electron, chạy bên trong chúng. Hai ubiquinone nằm trong màng, và cytochrome c nằm dưới màng, giữa III và IV. Ở mép tròn của nếp gấp bên phải, hai ATP synthase chĩa ra ngoài như những cây nấm. Một thanh tỉ lệ chỉ 10 nanômét."}
Một nếp gấp trong ti thể của tim, cắt ngang, với một hàng protein của nó. Đường viền và chỗ đứng trong màng lấy từ các cấu trúc đã đo: các phức hệ I, II, III và IV của người (5XTD, 8GS8, 5XTE, 5Z62), cytochrome *c* của người (3ZCF) và ATP synthase của người (8H9S). Chấm đỏ là các nhóm mang electron. Khoảng trống bên trong nếp gấp được vẽ rộng gấp khoảng hai lần, và một màng thật thì chật hơn nhiều.
:::

Một con bướm đêm đậu trên lam kính dưới kính hiển vi. Đó là bướm sáp, một loài côn trùng nhỏ màu nâu có sâu non ăn tầng ong. Cánh của nó bị giữ lại, nhưng các cơ vẫy cánh vẫn đang làm việc. Ánh sáng chiếu xuyên qua các cơ ấy, và một lăng kính nhỏ đặt ở chỗ thị kính tách ánh sáng thành các màu.

Người ngồi bên lăng kính, ở Cambridge, là David Keilin. Giữa các màu, ông thấy những vạch tối, và những vạch ấy không đứng yên. Khi cơ chuyển từ nghỉ sang làm việc hay ngược lại, chúng hiện ra rồi biến mất [@tate1965]. Một khối men bánh mì đặc sệt cũng có đúng những vạch ấy. Lắc nó với không khí, các vạch mờ đi. Để yên, và chỉ trong chốc lát chúng trở lại.

Có một thứ gì đó trong cơ và trong nấm men đổi màu khi oxygen tới. Năm 1925 Keilin đặt cho nó một cái tên chỉ có nghĩa là "màu của tế bào": cytochrome [@keilin1925].

Bạn hít oxygen vào chừng mười lăm lần một phút, và bạn đã làm thế suốt đời. Chương 6, Chu trình Krebs, kết thúc bằng một kết quả lạ: carbon dioxide mà bạn thở ra được làm nên mà không cần chút oxygen nào của không khí. **Vậy oxygen đi đâu, và bạn được gì từ nó?**

Nó đi tới một hàng protein trong một tấm màng gấp nếp. Electron từ thức ăn của bạn chạy dọc theo hàng ấy, và oxygen đợi ở cuối. Trên đường đi chúng làm một công mà bạn đếm được, và phép đếm ấy cho biết một glucose cho bao nhiêu ATP. Sách cũ nói 38. Bạn sẽ thấy vì sao bây giờ sách không còn nói thế.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ màng trong với bốn phức hệ, hai chất mang nhỏ và ATP synthase, và nói ở mỗi nơi cái gì đi vào, cái gì đi ra;
- xếp các chất mang theo thứ tự từ ba loại thí nghiệm;
- đếm số proton được chuyển cho một NADH và một FADH₂, và đổi con số ấy ra ATP;
- tính số ATP từ một glucose, nói rõ bạn đã giả định điều gì, và vì sao đáp số không phải là số nguyên;
- giải thích electron từ bào tương vào chuỗi bằng cách nào, dù NADH không vào được;
- phân biệt ba cách mà chuỗi hỏng: không có oxygen, đầu cuối bị chặn, và màng bị rò.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi.

::: check chk:m2-07-ready
1. Một NADH mang bao nhiêu electron? (Chương 3, Các chất mang electron.)
2. Hai cặp có thế −0,32 V và +0,82 V. Electron tự chạy từ cặp nào sang cặp nào? (Tập F2, Oxi hoá - khử và kim loại.)
3. Một vòng của chu trình Krebs nạp đầy những chất mang nào, mỗi loại bao nhiêu? (Chương 6, Chu trình Krebs.)
4. Hai lớp màng của ti thể bao lấy những khoang nào, và phòng trong cùng tên là gì? (Tập C1, Các trạm năng lượng.)
5. Đường phân thu được bao nhiêu ATP từ một glucose, và nó còn nạp đầy cái gì nữa? (Chương 4, Cắt đôi phân tử đường.)
:::

## Bản đồ của chương

@fig:m2-07-chapter-map cho thấy lối đi. Mục 1 và 2 nói về chỗ đứng và thứ tự của các chất mang, mục 3 và 4 đếm proton và ATP, mục 5 đưa electron từ bên ngoài vào, và mục 6 cho chuỗi hỏng.

::: figure fig:m2-07-chapter-map {fig=m2-07-chapter-map width=1 alt="Sáu ô có đánh số xếp thành hai hàng, mỗi hàng ba ô, nối nhau bằng mũi tên, và bên phải là bản đồ chuyển hoá thu nhỏ với chuỗi hô hấp được tô màu. 1, phòng gấp nếp: một tấm màng có ba nếp gấp. 2, bốn trạm: bốn đĩa tròn xếp hàng, hai đĩa đầy và hai đĩa rỗng. 3, ra rồi vào: hai mũi tên xuyên qua một tấm màng. 4, chừng ba mươi: sáu đồng xu và một dấu hỏi. 5, các con thoi: một vòng gồm hai mũi tên xuyên qua một tấm màng. 6, khi đứng yên: bốn đĩa đầy và một dấu chéo."}
Các con số là số của các mục, và bản đồ nhỏ cho biết bạn đang ở đâu trong tập sách.
:::

## Dự đoán

Hãy viết câu trả lời của bạn ra giấy trước khi đọc tiếp.

1. Bạn lấy một xentimét khối ti thể của tim, bằng một viên đường, và trải hết màng trong của chúng ra. Nó phủ kín một tờ giấy, một cái bàn hay sàn của một căn phòng?
2. Một số sách giáo khoa cũ nói một glucose cho 38 ATP. Con số được chấp nhận ngày nay lớn hơn, nhỏ hơn một chút hay chưa tới một nửa?
3. Một chất độc làm màng trong bị rò proton mà để nguyên mọi protein của chuỗi. Khi ấy tế bào dùng nhiều oxygen hơn, bằng trước hay ít hơn?

@sec:a-folded-room-for-oxygen trả lời câu thứ nhất, @sec:thirty-not-thirty-eight câu thứ hai, và @sec:when-the-chain-stands-still câu thứ ba.
