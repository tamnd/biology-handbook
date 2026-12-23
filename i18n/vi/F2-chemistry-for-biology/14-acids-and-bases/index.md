---
title: Acid và base
source: content/F2-chemistry-for-biology/14-acids-and-bases/index.md
source_hash: de2d0a06
translator: agent:f2-ch14
reviewed_by: ""
---

::: figure fig:f2-14-opening-plate {fig=f2-14-opening-plate width=1 alt="Một cảnh trong phòng thí nghiệm của một xưởng bia ở Copenhagen khoảng năm 1909. Bên trái, một nhà hoá học mặc áo choàng trắng giơ một bình dịch bia nhạt màu lên ánh sáng và đọc một cuốn sổ. Bên phải, một dải dọc cao đứng cho thang đo mà ông sắp đặt tên, đánh dấu pH từ 0 ở dưới đáy đến 14 ở trên đỉnh, với vài chất lỏng quen thuộc đặt dọc theo nó: nước chanh ở thấp, nước tinh khiết ở vạch giữa là 7, và nước xà phòng ở cao. Một chú thích dưới dải viết một con số cho biết một chất lỏng acid đến đâu, và mỗi bước đứng cho mười lần."}
Copenhagen, khoảng năm 1909. Trong phòng thí nghiệm của xưởng bia Carlsberg, Soren Sorensen cần một con số duy nhất cho biết một mẻ dịch bia acid đến đâu, vì men và enzyme phụ thuộc vào điều đó. Ông định nghĩa con số ấy và gọi nó là pH. Nó chạy từ thấp, cho một acid gắt, đến cao, cho một base như xà phòng, và mỗi bước bằng một đứng cho một thay đổi gấp mười lần lượng acid [@sorensen1909].
:::

Bia hỏng khi nó trở nên quá acid, và các enzyme phân giải tinh bột của nó chỉ làm việc trong một dải độ acid hẹp. Soren Sorensen, một nhà hoá học ở xưởng bia Carlsberg tại Copenhagen, phải đo độ acid ấy và ghi nó lại. Cái khó là lượng hạt acid trong một chất lỏng trải rộng hơn một triệu lần, từ một acid gắt đến một base như xà phòng. Không thang đo thông thường nào chứa nổi một khoảng rộng như vậy. Năm 1909 Sorensen đưa ra lời đáp mà hoá học và sinh học đã dùng từ đó đến nay: lấy logarithm, và đếm độ acid theo luỹ thừa của mười [@sorensen1909]. Ông gọi con số ấy là pH. Trên thang của ông nước chanh nằm gần 2, nước tinh khiết ở 7, và một dung dịch xà phòng gần 12.

Chương này dựng nên ý tưởng nằm dưới con số ấy. Một acid không phải là một loại nguy hiểm hay một vị chua; nó là một hạt cho đi một ion hydrogen, còn một base là hạt nhận ion ấy. Ta theo chân cái ion hydrogen duy nhất ấy khi nó di chuyển. Ta thấy rằng ngay cả nước tinh khiết cũng chuyền ion giữa chính các phân tử của nó, một chút xíu, và sự trao đổi mờ nhạt này đặt ra điểm giữa của thang đo. Ta đặt con số của Sorensen trên một nền vững, và ta học vì sao một bước pH nghĩa là mười lần lượng ion hydrogen. Ta phân acid thành loại mạnh, loại cho đi ion trọn vẹn, và loại yếu, loại giữ lại phần lớn ion, và ta đo sự giữ lại ấy bằng một hằng số. Cuối cùng ta quay về cơ thể, nơi dạ dày chạy gần pH 2, máu giữ gần pH 7.4, và mỗi protein mang một kiểu điện tích mà độ acid đặt ra.

## Mục tiêu

Sau chương này bạn có thể:

- nói điều gì làm một chất trở thành một acid hay một base, theo ion hydrogen mà nó cho hoặc nhận;
- tìm các cặp liên hợp trong một phản ứng, và gọi tên acid và base ở mỗi bên;
- giải thích vì sao ngay cả nước tinh khiết cũng chứa vài ion, và dùng hằng số $K_\mathrm{w}$;
- đọc thang pH, và nói một bước pH nghĩa là gì với lượng ion hydrogen;
- phân biệt một acid mạnh với một acid yếu, và nói các hằng số $K_\mathrm{a}$ và $\mathrm{p}K_\mathrm{a}$ đo cái gì;
- dùng những ý tưởng này cho các acid và base của cơ thể, từ dạ dày đến máu.

## Bạn đã sẵn sàng chưa?

Hãy trả lời bốn câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f2-14-ready
1. Một [[mole]] là gì, và [[concentration]] của một dung dịch đo cái gì? (Chương 7.)
2. Một phản ứng thuận nghịch đạt tới [[chemical-equilibrium]], với một [[equilibrium-constant]] $K$. Trong một câu mỗi từ, hai từ này nghĩa là gì? (Chương 13.)
3. $\log_{10} 1000$ bằng bao nhiêu, và $\log_{10} 0.001$ bằng bao nhiêu? (Toán phổ thông, và math3:S18.)
4. Một nguyên tử hydrogen mất đi một electron duy nhất của nó là một [[ion]] hydrogen, viết là $\mathrm{H^+}$. Còn lại gì của nguyên tử? (Chương 1 và 2.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:f2-14-chapter-map. Nó bắt đầu từ việc một acid làm gì với một ion hydrogen duy nhất và theo chân ion ấy qua một phản ứng. Rồi nó tìm ion trong nước tinh khiết, đếm ion trên thang pH, và phân loại acid theo mức chúng cho ion đi dễ dàng đến đâu. Lối đi kết thúc trong cơ thể. Hãy đọc các mục theo thứ tự: mỗi mục dùng mục trước nó.

::: figure fig:f2-14-chapter-map {fig=f2-14-chapter-map width=0.9 alt="Một lối đi với sáu chặng, từ trái sang phải. Một acid làm gì, một phân tử chuyền một ion hydrogen nhỏ sang một phân tử khác. Các cặp liên hợp, hai ô nối với nhau, một ô có một ion hydrogen và một ô không có. Nước tự tách, hai phân tử nước trao đổi một ion hydrogen. Thang pH, một cái thước ngắn đánh dấu 0 đến 14. Mạnh và yếu, hai cốc, một cốc tách hoàn toàn thành ion và một cốc phần lớn còn nguyên. Các acid và base của sự sống, một dạ dày và một giọt máu. Chặng cuối được vẽ to hơn một chút."}
Sáu chặng. Đầu tiên, một acid và một base làm gì: cho hoặc nhận một ion hydrogen. Rồi các cặp liên hợp nối hai bên của phản ứng. Rồi sự tự tách mờ nhạt của nước, cái đặt ra điểm giữa của thang đo. Rồi thang pH, nơi một bước nghĩa là mười lần lượng ion hydrogen. Rồi sự phân chia giữa acid mạnh và acid yếu, và hằng số đo nó. Cuối cùng, các acid và base của cơ thể.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai thì có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Nước chanh có vị gắt, gắt hơn nhiều so với giấm. Một người bạn nói: "Nước chanh chắc hẳn là một acid mạnh, vì nó chua đến thế." Bạn có đồng ý không? Trả lời có hay không, và nói vì sao.
2. Bạn thêm acid vào nước và pH giảm từ 5 xuống 4, rồi bạn thêm nữa và nó giảm từ 4 xuống 3. Mỗi bước bằng một có lấy đi cùng một lượng ion hydrogen không, hay một lượng khác nhau? Hãy viết phỏng đoán của bạn.

@sec:strong-and-weak trả lời câu hỏi thứ nhất, và @sec:the-ph-scale trả lời câu hỏi thứ hai.
