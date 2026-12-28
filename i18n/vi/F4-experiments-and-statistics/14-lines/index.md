---
title: Đường thẳng
source: content/F4-experiments-and-statistics/14-lines/index.md
source_hash: cfd60d9c
translator: agent:f4-ch14
reviewed_by: ""
---

::: figure fig:f4-14-opening-plate {fig=f4-14-opening-plate width=1 alt="Một biểu đồ phân tán. Trục ngang là nhiệt độ không khí tính bằng độ C, từ khoảng mười đến hai mươi bốn. Trục dọc là số tiếng gáy của một con dế cây trong mười lăm giây, từ khoảng hai mươi đến bốn mươi lăm. Năm điểm đi lên từ góc dưới bên trái đến góc trên bên phải: một buổi tối mát gần mười bốn độ nằm thấp ở khoảng hai mươi sáu tiếng gáy, và một buổi tối ấm gần hai mươi hai độ nằm cao ở khoảng bốn mươi ba tiếng gáy. Các điểm nằm sát một đường thẳng đi lên, vẽ mờ qua chúng. Một dòng tiêu đề hỏi, một phép đo có cho biết phép đo kia không?"}
Các con số được đặt ra cho chương này, và mỗi điểm là một buổi tối: nhiệt độ không khí nằm dọc theo đáy, nhịp gáy của một con dế cây nằm theo cạnh bên. Các điểm không rải rác tuỳ tiện. Chúng cùng đi lên, sát một đường thẳng dốc lên về bên phải. Chương này hỏi đường thẳng đó nói gì, các điểm bám nó chặt đến đâu, và bạn được tin nó xa đến đâu. Không khí càng ấm, dế gáy càng nhanh, đủ sát một đường thẳng để bạn có thể đọc nhiệt độ từ tiếng gáy.
:::

Bạn đã đo hai thứ trên mỗi cá thể, không phải một. Nhiệt độ không khí và nhịp gáy vào mỗi buổi tối trong vài buổi tối. Chiều dài và chiều rộng của mỗi chiếc lá. Khối lượng cơ thể và nhịp tim lúc nghỉ của mỗi con vật. Một phép đo cho mỗi cá thể là việc của các chương trước; hai phép đo cho mỗi cá thể là một loại câu hỏi mới. Bạn không còn hỏi giữa nằm ở đâu hay độ trải rộng bao nhiêu. Bạn hỏi hai phép đo có đi cùng nhau không, và nếu có thì đi cùng bao nhiêu.

Bước đầu vẫn như mọi khi: vẽ dữ liệu và nhìn. Một đồ thị của hai phép đo, mỗi cá thể một điểm, cho thấy ngay chúng cùng tăng, đi ngược nhau, hay không để ý đến nhau. Khi các điểm rơi gần một đường thẳng, hai con số nắm được phần lớn những gì đồ thị cho thấy. Một con số nói các điểm bám một đường thẳng chặt đến đâu, từ một đám lỏng đến một hàng gọn. Cái kia là chính đường thẳng: độ dốc của nó nói phép đo thứ hai thay đổi bao nhiêu cho mỗi bước của phép đo thứ nhất, theo đơn vị bạn đã đo.

Hai lời cảnh báo khép lại chương, vì một đường thẳng dễ bị đọc quá mức. Một đường khít giữa hai phép đo không có nghĩa là cái này gây ra cái kia; một thứ thứ ba, được đo hay không, có thể đẩy cả hai cùng lúc và làm giả mối liên hệ. Và một đường thẳng khớp với dữ liệu từ 14 đến 22 độ không nói gì về 2 độ hay 40 độ, nơi con dế im lặng hoặc đã chết. Đường thẳng đúng ở nơi có dữ liệu. Quá rìa đó, nó là một phỏng đoán.

Chương này dựng trên trung bình và độ lệch chuẩn của Chương 7 và trên thói quen vẽ trước của Chương 6. Nó bắt đầu từ biểu đồ phân tán, dựng hệ số tương quan thành một con số không đơn vị cho độ mạnh của một mối liên hệ thẳng, khớp đường thẳng nằm sát các điểm nhất, và kết thúc bằng hai lời cảnh báo. Ví dụ làm bằng tay xuyên suốt là con dế và cái nhiệt kế, một mối liên hệ mà các nhà sinh học đã đo từ thế kỉ mười chín [@dolbear1897].

## Mục tiêu

Sau chương này bạn có thể:

- vẽ một biểu đồ phân tán của hai phép đo, mỗi cá thể một điểm, và đọc hướng, dạng và độ mạnh của nó;
- nói hệ số tương quan đo cái gì, cho biết dấu của nó và phạm vi của nó từ trừ một đến một, và tính nó bằng tay cho một tập nhỏ các cặp;
- khớp đường bình phương tối thiểu với một tập điểm, tìm độ dốc và tung độ gốc của nó, và nói độ dốc nghĩa là gì theo đơn vị của dữ liệu;
- giải thích vì sao một tương quan chặt giữa hai phép đo không phải là bằng chứng rằng cái này gây ra cái kia, và nêu tên một biến ẩn có thể chi phối cả hai;
- nói vì sao một đường đã khớp không được đọc ngoài phạm vi của dữ liệu, và cho một ví dụ mà việc đọc quá rìa cho một câu trả lời sai hẳn.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-14-ready
1. Bạn tính trung bình của một tập số đo thế nào? (Tập F4, Chương 7.)
2. Độ lệch chuẩn của một tập số đo cho bạn biết gì, và nó được dựng từ các độ lệch ra sao? (Tập F4, Chương 7.)
3. Vì sao cuốn sách bảo bạn vẽ dữ liệu trước khi tính bất cứ thứ gì? (Tập F4, Chương 6.)
4. Một đường thẳng được viết là $y = a + bx$. Các số $a$ và $b$ làm gì với đường thẳng? (Toán học nhà trường.)
5. Trên một cặp trục, điểm có phép đo thứ nhất là 3 và phép đo thứ hai là 7 nằm ở đâu? (Toán học nhà trường.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:f4-14-chapter-map. Chặng đầu vẽ hai phép đo, hai chặng giữa biến bức tranh thành con số, và hai chặng cuối giữ cho bạn không đọc đường thẳng quá xa.

::: figure fig:f4-14-chapter-map {fig=f4-14-chapter-map width=0.9 alt="Một lối đi có năm chặng, từ trái sang phải, mỗi chặng một con số và một biểu tượng nhỏ. Một, biểu đồ phân tán, một đám điểm đi lên về bên phải. Hai, hệ số tương quan, một trục số từ trừ một đến một. Ba, đường bình phương tối thiểu, một đường thẳng qua một đám điểm với các đoạn dọc ngắn nối tới các điểm. Bốn, tương quan không phải nhân quả, hai mũi tên đi ra từ một vòng tròn giấu ở phía trên. Năm, vượt ngoài dữ liệu, một đường chạy ra khỏi rìa hộp điểm của nó vào một dấu hỏi. Chặng đầu vẽ dữ liệu, hai chặng giữa đo đường thẳng, và hai chặng cuối cảnh báo chống đọc quá mức."}
Năm chặng, theo thứ tự bạn gặp. Bạn vẽ hai phép đo trong @sec:the-scatter-plot, đo độ mạnh của mối liên hệ trong @sec:the-correlation-coefficient, khớp đường thẳng trong @sec:the-least-squares-line, gặp cái bẫy đọc một mối liên hệ thành một nguyên nhân trong @sec:correlation-is-not-causation, và học vì sao đường thẳng dừng ở rìa dữ liệu trong @sec:beyond-the-data.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai thì hữu ích: bạn sẽ biết khoảnh khắc mình đổi ý.

1. Bạn vẽ nhịp gáy theo nhiệt độ không khí cho nhiều buổi tối và các điểm đi lên sát một đường thẳng. Một đường khít có chứng minh rằng hơi ấm làm dế gáy nhanh hơn không? Viết có hoặc không và một lí do.
2. Đường thẳng qua dữ liệu dế đứng ở 26 tiếng gáy tại 14 độ và tăng khoảng 2 tiếng gáy cho mỗi độ. Nếu bạn đọc đường thẳng xuống tới 0 độ, nó sẽ cho nhịp gáy bao nhiêu, và điều đó có đáng tin không? Viết một con số và một từ.

@sec:correlation-is-not-causation trả lời câu hỏi đầu, và @sec:beyond-the-data trả lời câu hỏi thứ hai.
