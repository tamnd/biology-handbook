---
title: Ngẫu nhiên
source: content/E1-evolution/07-chance/index.md
source_hash: 25cd9d6b
translator: agent:e1-ch07
reviewed_by: ""
---

::: figure fig:e1-07-opening-plate {fig=e1-07-opening-plate width=1 alt="Hình vẽ một bãi biển, phía sau là biển. Bên trái, một con hải tượng phương bắc đực to lớn có chiếc mũi thõng xuống đang ngẩng đầu. Bên cạnh nó là vài con cái nhỏ hơn và hai con non sẫm màu. Phía trên bầy hải tượng có hai hàng ô nhỏ, biểu diễn cùng một đoạn DNA của mười con vật. Ở hàng trên, ghi trước 1892, các ô có bốn kiểu tô khác nhau. Ở hàng dưới, ghi ngày nay, cả mười ô có cùng một kiểu tô, trừ một ô."}
Hải tượng phương bắc trên một bãi biển. Thợ săn chỉ để sót lại vài con, và ngày nay có hơn 200 000 con [@hoelzel2024]. Các ô cho thấy điều mà số lượng con vật che đi: nhiều biến thể trong gene của chúng đã mất. Đây là hình vẽ, và các ô được đặt ra để minh hoạ ý tưởng.
:::

Mùa đông, các bãi biển California đầy hải tượng phương bắc, *Mirounga angustirostris*. Con đực gầm, con cái nằm sát bên nhau, và những con non màu đen gọi mẹ đòi bú. Nhìn cảnh ấy, bạn sẽ không nghĩ rằng có gì đang thiếu. Nhưng vào thập niên 1970, hai nhà sinh học tìm khác biệt giữa những con vật này ở 21 protein của chúng, và không tìm thấy khác biệt nào [@bonnell1974]. Ở phần lớn các loài, một số protein trong đó hẳn đã có hai dạng trở lên.

Nguyên nhân nằm ở khoảng một thế kỉ trước đó. Người ta giết hải tượng để lấy dầu trong lớp mỡ của chúng, và đến thập niên 1890 ai cũng nghĩ loài này đã hết [@hoffman2024]. Vài con còn sót lại trên một hòn đảo xa bờ biển Mexico. Mọi con hải tượng phương bắc sống hôm nay đều là con cháu của chúng. Số lượng hải tượng đã trở lại, còn các biến thể thì không.

Những con sống sót mang biến thể nào? Theo những gì ta biết, đó không phải là các biến thể tốt nhất. Chúng mang những biến thể tình cờ có mặt trong những con vật tình cờ sống sót. Chương 5 và 6 đã theo dõi những biến thể lan rộng vì chúng có ích. Chương này bỏ cái ích ấy đi. Hai biến thể tốt như nhau, một thế hệ mới ra đời, và một trong hai vẫn trở nên phổ biến hơn. **Điều gì xảy ra khi không biến thể nào tốt hơn?**

Bạn sẽ trả lời câu hỏi này bằng một cốc hạt, bằng 107 chai ruồi, và cuối cùng bằng bầy hải tượng trên bãi biển. Ở cuối chương là trường hợp khó hơn, khi một biến thể tốt hơn một chút mà ngẫu nhiên vẫn thắng.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích bằng một cốc hạt vì sao tỉ lệ của một biến thể thay đổi từ thế hệ này sang thế hệ sau khi không biến thể nào tốt hơn;
- đọc kết quả thí nghiệm ruồi của Peter Buri, và nói mỗi phần của thiết kế loại trừ cách giải thích nào;
- tính xem một quần thể có kích thước cho trước mất độ đa dạng do ngẫu nhiên nhanh đến mức nào, và nói phép tính ấy giả định những gì;
- phát biểu xác suất để một biến thể trung tính chiếm trọn một quần thể, và nêu lập luận cho nó;
- phân biệt hiệu ứng kẻ sáng lập với hiệu ứng thắt cổ chai, và nói mỗi hiệu ứng làm gì với biến thể phổ biến và biến thể hiếm;
- đánh giá xem ngẫu nhiên hay một lợi thế nhỏ quyết định số phận của một biến thể trong một quần thể có kích thước cho trước.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu chưa trả lời được, hãy đọc lại chỗ ghi sau câu hỏi. Đáp án nằm ở đầu phần lời giải.

::: check chk:e1-07-ready
1. Một con ruồi hay một người có bao nhiêu bản sao của một gene trong mỗi tế bào cơ thể, và bao nhiêu bản đi vào một trứng hay một tinh trùng? (Tập G1, Chương 2.)
2. Một quần thể 50 con chuột có 30 bản sao của allele $A$ của một gene và 70 bản sao của allele $a$. Tần số allele của $A$ là bao nhiêu? (Chương 1.)
3. Bạn tung một đồng xu cân đối mười lần. Bạn kì vọng bao nhiêu mặt ngửa, và có phải lúc nào bạn cũng được đúng số ấy không? (Tập G1, Chương 3.)
4. Giá trị thích nghi của một kiểu đo điều gì? (Chương 5.)
5. Hai sự kiện không ảnh hưởng đến nhau, và mỗi sự kiện có xác suất 1/2. Xác suất để cả hai cùng xảy ra là bao nhiêu? (Tập G1, Chương 3.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:e1-07-chapter-map. Điểm dừng đầu là một cốc hạt, nơi bạn tạo ra ngẫu nhiên bằng chính tay mình. Điểm thứ hai cho thấy cùng điều đó ở ruồi sống. Hai điểm tiếp theo hỏi độ đa dạng mất nhanh đến đâu và biến thể nào còn lại ở cuối. Rồi đến hai chuyện có thật: một cuộc cập bến trên đảo và một loài suýt tuyệt chủng. Ở điểm dừng cuối, ngẫu nhiên gặp chọn lọc.

::: figure fig:e1-07-chapter-map {fig=e1-07-chapter-map width=0.95 alt="Một con đường với bảy điểm dừng xếp thành hai hàng. Hàng trên, từ trái sang phải: một cốc đựng hạt, tên là một cốc hạt; một hàng ba cái chai, tên là 107 chai; một đường lên xuống giữa hai biên, tên là đa dạng mất dần; các dòng con cháu nhập lại ở một chấm, tên là một bản sao thắng hết. Hàng dưới, từ trái sang phải: một hòn đảo có hai chấm, tên là vài kẻ cập bến; cổ của một cái chai, tên là cổ chai; một cái cân, tên là ngẫu nhiên và lợi thế."}
Bảy điểm dừng. Ở bốn điểm đầu không biến thể nào tốt hơn, và bạn tìm ra các quy tắc. Ở hai điểm tiếp theo, các quy tắc giải thích những hòn đảo và bầy hải tượng. Điểm cuối hỏi khi nào một lợi thế nhỏ có ý nghĩa.
:::

## Tiên đoán

Hãy viết câu trả lời cho ba câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Một dự đoán sai vẫn có ích: bạn sẽ biết lúc nào mình đổi ý.

1. Bạn nuôi 100 chai, mỗi chai 16 con ruồi. Trong mỗi chai, một nửa số bản sao của một gene thuộc loại này và một nửa thuộc loại kia, và không loại nào tốt hơn. Sau 19 thế hệ, bạn chờ đợi bao nhiêu chai chỉ còn một loại: không chai nào, vài chai, hay khoảng một nửa?
2. Một biến thể trung tính bắt đầu ở 4 trong 20 bản sao của một gene. Xác suất để một ngày nào đó mọi bản sao đều thuộc loại này là bao nhiêu?
3. Một loài tụt xuống còn 20 con trong một thế hệ rồi đông trở lại. Trong một thế hệ ấy nó mất bao nhiêu độ đa dạng: gần như không mất gì, khoảng một nửa, hay gần hết?

@sec:a-hundred-and-seven-bottles trả lời câu thứ nhất, @sec:one-copy-takes-all câu thứ hai, và @sec:the-neck-of-the-bottle câu thứ ba.
