---
title: Phiên mã
source: content/G2-molecular-biology/05-transcription/index.md
source_hash: "507e4eda"
translator: agent:g2-ch05
reviewed_by: ""
---

::: figure fig:g2-05-opening-plate {fig=g2-05-opening-plate width=1 alt="Một vi khuẩn dài, hai đầu tròn, màu vàng nhạt. Một phage đầu sáu cạnh, chân mảnh đứng trên thành phía trên, và DNA của nó, một sợi đôi màu xanh lam, chạy vào tế bào. Mười một ribosome xám nằm trong tế bào. Một sợi màu cam, bản tin, rời DNA ở một khối màu tím mận và đi qua bốn ribosome."}
Một phage đã đưa DNA của nó (xanh lam) vào một vi khuẩn. Một enzyme (tím mận) làm ra một sợi RNA (cam) từ DNA ấy, và các ribosome cũ của vi khuẩn (xám) làm ra protein từ sợi này. Đây là hình vẽ và không theo tỉ lệ.
:::

Phage là virus của vi khuẩn. Khi DNA của nó vào một tế bào, tế bào chẳng bao lâu ngừng làm protein của mình và làm protein của phage. Không cần gì ngoài DNA đi vào. Các cỗ máy làm ra những protein mới đã có ở đó từ trước.

Tháng Sáu năm 1960, Sydney Brenner và François Jacob tới phòng thí nghiệm của Matthew Meselson ở Pasadena với một câu hỏi về các cỗ máy ấy. Tế bào có dựng những cỗ máy mới cho phage, với lệnh lắp sẵn bên trong không? Hay các cỗ máy cũ nhận lệnh từ bên ngoài, trên một thứ không ở lại lâu? Họ nuôi vi khuẩn bằng các nguyên tử nặng, cho phage vào, rồi chuyển chúng sang thức ăn có các nguyên tử nhẹ. Vậy mọi thứ cũ thì nặng, và mọi thứ mới thì nhẹ. Rồi họ quay các bộ phận trong một ống suốt một ngày rưỡi [@brenner1961].

Câu trả lời đi ra thành từng giọt từ một lỗ ở đáy ống. Các cỗ máy là cũ. Các lệnh là mới, và chúng làm bằng RNA. Trong một vi khuẩn đang lớn, phần lớn các lệnh như thế mất đi sau vài phút. **Làm sao một tế bào chép một gene, và không chép gene nào khác, lên một phân tử mà nó vứt đi sớm như vậy?**

Bạn sẽ theo việc chép ấy từ lần chạm đầu tiên tới chữ cuối cùng. Bạn sẽ tìm chỗ bắt đầu của gene trong 53 đoạn DNA thật, và thấy rằng một quy tắc nghe đơn giản thì chưa đủ. Cuối cùng bạn so một vi khuẩn với một tế bào của chính cơ thể bạn.

## Mục tiêu

Sau chương này bạn có thể:

- từ một thí nghiệm, nói vì sao mỗi ribosome không mang lệnh cho riêng một protein, và nói RNA thông tin là gì;
- viết RNA ứng với một đoạn DNA, kèm hai đầu của nó, và nói mạch nào đã được đọc;
- tìm hai hộp của một promoter trong một trình tự thật, cho chúng điểm, và nói vì sao điểm cao chưa làm nên một promoter;
- giải thích sigma làm gì, và tiên đoán điều xảy ra khi nó thiếu hoặc bị thay;
- theo RNA polymerase qua lúc bắt đầu, lúc dài ra và lúc dừng, và tính thời gian cho một gene;
- nêu tên ba RNA polymerase của nhân và các phần của promoter beta-globin ở người.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu sau câu hỏi. Các câu trả lời nằm ở đầu phần lời giải.

::: check chk:g2-05-ready
1. Một mạch DNA đọc là 5'-GATTC-3'. Hãy viết mạch kia kèm hai đầu của nó. (Chương 2, Chuỗi xoắn kép.)
2. Một mạch DNA mới dài ra theo chiều nào, và cái gì đem năng lượng tới cho mỗi bước? (Chương 3, Sao chép DNA.)
3. Làm sao một ống caesium chloride tách được DNA nặng khỏi DNA nhẹ? (Chương 3, Sao chép DNA.)
4. Các phage năm 1952 đưa gì vào tế bào, DNA hay protein, và chất đánh dấu nào cho thấy điều đó? (Chương 1, Gene làm bằng gì.)
5. Một đơn vị của RNA khác một đơn vị của DNA ở hai điểm nào? (Tập F3, Các phân tử của sự sống.)
:::

## Bản đồ của chương

@fig:g2-05-chapter-map chỉ đường đi. Mục 1 và 2 nói về *bản tin*: rằng nó có thật, và nó chép mạch nào. Mục 3 và 4 hỏi về *chỗ đứng*, nơi việc chép bắt đầu. Mục 5 đi hết *đường đi* từ đầu tới cuối. Mục 6 bước *vào trong nhân*.

::: figure fig:g2-05-chapter-map {fig=g2-05-chapter-map width=1 alt="Một bản đồ có sáu ô đánh số xếp thành bốn hàng, nối bằng mũi tên từ trên xuống. Bản tin: 1 đời ngắn ngủi và 2 một mạch. Chỗ đứng: 3 promoter và 4 sigma. Đường đi: 5 mở, dài, dừng. Trong nhân: 6 ba cỗ máy."}
Đường đi qua chương. Các con số là số của các mục. Mũi tên cho biết bạn cần gì trước khi đi tiếp.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Một phage vào một vi khuẩn. Protein của nó được làm trên những ribosome đã có từ trước, hay trên những ribosome mới?
2. Chỗ bắt đầu của nhiều gene ở *Escherichia coli* mang hai từ ngắn, mỗi từ sáu chữ. Trong 53 chỗ bắt đầu thật, bao nhiêu chỗ có cả hai từ không lỗi nào: gần như tất cả, khoảng một nửa, hay không chỗ nào?
3. Một gene trong tế bào cơ của người dài hơn hai triệu chữ. Một polymerase cần bao lâu để đi hết: vài giây, vài phút hay nhiều giờ?

@sec:a-message-that-does-not-last trả lời câu hỏi thứ nhất, @sec:where-the-polymerase-sits-down trả lời câu thứ hai, và @sec:transcription-across-scales trả lời câu thứ ba.
