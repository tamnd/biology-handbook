---
title: Biến thiên là tin tức
source: content/F4-experiments-and-statistics/07-variation-is-the-news/index.md
source_hash: 2ff1340f
translator: agent:f4-ch07
reviewed_by: ""
---

::: figure fig:f4-07-opening-plate {fig=f4-07-opening-plate width=1 alt="Nhiều lá của một loại cây, xếp thành các cột theo chiều dài dọc một đường gốc, lá ngắn nhất ở bên trái và lá dài nhất ở bên phải. Mỗi cột là một chồng hình lá nhỏ, một hình cho mỗi lá có chiều dài đó, và các cột tạo thành một đống duy nhất, thấp ở hai đầu và cao nhất ở giữa. Một đường thẳng đứng liền nét đánh dấu chiều dài trung bình dưới cột cao nhất. Một dấu ngoặc với tới một bước về mỗi phía của trung bình và được ghi nhãn hầu hết lá nằm trong một độ lệch chuẩn quanh trung bình. Một ghi chú bên cạnh đọc các lá đều cùng một loại, mọc cùng nhau, thế mà không có hai lá nào cùng chiều dài, và độ trải mới là tin tức."}
Lá của một loại, mọc cùng nhau, xếp theo chiều dài. Các chiều dài được đặt ra cho chương này. Không có hai lá nào giống nhau, và các chiều dài dồn lại gần một giá trị giữa với ít lá hơn ở hai đầu. Độ trải đó không phải nhiễu của cái thước. Nó là một tính chất thật của nhóm sống, và chương này nói về cách đo nó.
:::

Đo chiều dài của năm mươi lá từ một cây và bạn sẽ không nhận được năm mươi bản sao của một con số. Bạn sẽ nhận được năm mươi con số khác nhau, dồn lại gần một giá trị giữa, với vài lá ngắn và vài lá dài ở hai đầu. Đo nhịp tim nghỉ của ba mươi người cùng tuổi, hay khối lượng của những con chuột trong một lứa, hay số trứng trong một ổ, và điều tương tự xảy ra. Vật sống của một loại, được đối xử như nhau, vẫn khác nhau. Độ trải này là sự thật đầu tiên của dữ liệu sinh học, và người mới gặp nó như một phiền toái: nó cản việc nhìn thấy tác dụng. Chương này mời bạn lật ngược điều đó. Độ trải không cản tin tức. Với một nhà sinh học, độ trải thường chính là tin tức.

Hãy nghĩ xem độ trải nói với bạn điều gì. Nó cho biết một nhóm đồng nhất hay đa dạng đến đâu, một sự thật về thế giới sống đáng biết tự thân nó. Nó đặt thang để bạn phán xét một khác biệt giữa các nhóm: một khoảng cách \qty{2}{cm} giữa hai loại lá có nghĩa này nếu lá của một loại biến thiên một milimét và nghĩa khác nếu chúng biến thiên năm xentimét. Và nó không mất đi khi bạn thu thập thêm dữ liệu. Trung bình của một mẫu lớn nằm gần sự thật hơn trung bình của một mẫu nhỏ, nhưng độ trải của các cá thể giữ nguyên gần như cũ dù bạn đo bao nhiêu, vì nó thuộc về vật sống chứ không thuộc về công sức của bạn. Điểm cuối ấy là bản lề của chương này và là điểm bị bỏ qua nhiều nhất.

Vậy bạn cần một con số nói một tập số đo trải rộng đến đâu. Khoảng biến thiên, khoảng cách từ giá trị nhỏ nhất đến lớn nhất, là thứ đầu tiên ai cũng với lấy, và nó yếu, vì nó dựa vào hai giá trị xa nhất mà bỏ hết phần còn lại. Thước đo mà cả môn học dựng lên là độ lệch chuẩn, hỏi một số đo điển hình nằm xa trung bình bao nhiêu. Chương này dựng nó từ nền, trong ba bước, độ lệch, phương sai và căn của nó, rồi cho thấy nó làm được và không làm được gì. Công thức ở trường đã ở sau bạn, từ Tập S25 và từ math3:S22. Ở đây bạn học con số ấy có nghĩa gì với một nhóm vật sống.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao độ trải của một tập số đo là một sự thật đáng báo cáo, không phải một phiền toái để giấu;
- tính độ lệch của mỗi số đo so với trung bình, và nói vì sao các độ lệch cộng lại bằng không;
- dựng phương sai là độ lệch bình phương trung bình, và nói vì sao các độ lệch được bình phương trước khi cộng;
- lấy độ lệch chuẩn là căn của phương sai, đọc nó trên một biểu đồ tần suất, và cho đơn vị của nó;
- nói vì sao độ lệch chuẩn của các cá thể không co lại khi mẫu lớn lên, và phân biệt nó với sai số chuẩn của chương sau;
- dùng hệ số biến thiên để so sánh độ trải của hai nhóm được đo trên các thang khác nhau.

## Bạn đã sẵn sàng chưa?

Trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f4-07-ready
1. Tính trung bình của năm số này: 8, 9, 10, 11, 12. (Tập S25.)
2. Bình phương một số nghĩa là gì, và bình phương của một số âm là dương hay âm? (Toán phổ thông.)
3. Căn bậc hai của 9 là bao nhiêu, và căn bậc hai của 2 vào khoảng bao nhiêu? (Toán phổ thông.)
4. Một tập chiều dài lá được đo bằng xentimét. Chiều dài có đơn vị gì, và một chiều dài nhân một chiều dài có đơn vị gì? (math3:S22.)
5. Bạn đo khối lượng của mười con chuột rồi của một nghìn con chuột cùng loại. Trung bình nào bạn tin nằm gần khối lượng trung bình thật hơn, và vì sao? (Tập S25.)
:::

## Bản đồ của chương

Đường đi qua chương ở trong @fig:f4-07-chapter-map. Chặng đầu nêu lí lẽ rằng độ trải đáng có một con số riêng. Hai chặng tiếp dựng con số ấy trong hai bước, phương sai rồi độ lệch chuẩn. Hai chặng cuối nói con số ấy làm gì: rằng nó giữ vững khi mẫu lớn lên, và cách so sánh nó giữa các nhóm kích thước khác nhau.

::: figure fig:f4-07-chapter-map {fig=f4-07-chapter-map width=0.9 alt="Một con đường có năm chặng, từ trái sang phải, mỗi chặng có một con số và một hình nhỏ. Một, độ trải là điều cốt yếu, một hàng chấm cao thấp khác nhau. Hai, độ lệch và phương sai, một mũi tên từ một chấm đến một đường giữa với một ô vuông nhỏ trên đó. Ba, độ lệch chuẩn, một dấu căn bậc hai trên ô vuông ấy. Bốn, độ trải không co lại, một biểu đồ tần suất thô nằm trên một biểu đồ mịn cùng bề rộng. Năm, so sánh các độ trải, một con chuột bên một con voi với các thẻ phần trăm bằng nhau. Chặng đầu nêu lí lẽ cho độ trải, hai chặng tiếp dựng con số, và hai chặng cuối đưa nó vào việc."}
Năm chặng, theo thứ tự bạn gặp. Bạn nêu lí lẽ cho độ trải ở @sec:spread-is-the-point, dựng phương sai ở @sec:the-deviation-and-the-variance, lấy căn của nó ở @sec:the-standard-deviation, thấy vì sao nó giữ vững ở @sec:spread-does-not-shrink, và so sánh các độ trải giữa các thang ở @sec:comparing-spreads.
:::

## Dự đoán

Viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Bạn đo chiều dài cánh của mười con chim sẻ và tính được một độ lệch chuẩn \qty{3}{mm}. Một người bạn đo một nghìn con chim sẻ cùng loại trong cùng khu rừng. Bạn có mong độ lệch chuẩn của người bạn nhỏ hơn nhiều so với của bạn, vào khoảng bằng, hay lớn hơn nhiều? Viết câu trả lời và một lí do.
2. Hai nhóm có cùng khối lượng trung bình. Một là một lứa chuột, nhóm kia là một đàn voi. Có người nói đàn voi biến thiên nhiều hơn, vì khối lượng của chúng chênh nhau hàng trăm kilôgam trong khi các con chuột chênh nhau vài gam. Đó có phải một cách công bằng để so sánh hai nhóm đa dạng đến đâu không? Viết có hay không, và một lí do.

@sec:spread-does-not-shrink trả lời câu hỏi thứ nhất, và @sec:comparing-spreads trả lời câu thứ hai.
