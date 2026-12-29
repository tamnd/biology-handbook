---
title: Cùng các gene, khác RNA thông tin
source: content/G2-molecular-biology/11-gene-control-in-eukaryotes/02-same-genes-other-messages.md
source_hash: "19e12cf4"
translator: agent:g2-ch11
reviewed_by: ""
---

Hãy lấy một giọt máu người và một mẩu gan người. Phá vỡ các tế bào, bỏ DNA và protein đi, giữ RNA lại. Bây giờ hãy rút ngẫu nhiên một triệu RNA thông tin từ mỗi ống, và ghi lại từng cái đến từ gene nào.

Hai loại tế bào có cùng một DNA. Vậy mà hai danh sách trông như của hai con vật khác nhau. Trong máu, khoảng 267 000 trong một triệu RNA thông tin đến từ một gene, *HBB*, gene của chuỗi beta trong [[haemoglobin>]]. Trong gan, chính gene ấy cho 367. Gene *ALB*, của protein chính trong huyết tương, cho 25 201 RNA thông tin trong gan và hai hay ba trong máu [@gtex2020].

Những số đếm như thế gọi là *số bản phiên mã trên một triệu*, viết tắt là TPM. Một dự án tên là GTEx đã làm chúng cho hàng chục mô, từ 838 người đã mất mà gia đình đồng ý hiến. @fig:g2-11-tissue-messages cho thấy tám gene trong bảy mô. Hình dùng giá trị ở giữa của mọi người hiến.

::: figure fig:g2-11-tissue-messages {fig=g2-11-tissue-messages width=1 alt="Một bảng gồm các hình tròn, với tám gene là các hàng và bảy mô là các cột. HBB có hình tròn lớn nhất ở máu, ALB ở gan, PRSS1 ở tuỵ, PGC ở dạ dày, CKM ở cơ, KRT1 ở da và TG ở tuyến giáp. Các hình tròn này nằm trên một đường chéo và có màu cam. Các hình tròn khác của những hàng ấy nhỏ hơn và nhạt màu. Hàng cuối, ACTB, có một hình tròn lớn màu xanh ở mỗi mô."}
RNA thông tin của tám gene trong bảy mô người. Màu cam đánh dấu mô có nhiều RNA thông tin nhất của một gene. Diện tích hình tròn tăng theo logarit của số đếm, nên một hình tròn nhỏ có thể ứng với một phần nghìn của một hình tròn lớn [@gtex2020].
:::

Hãy đọc từng hàng một. Gene của enzyme *PRSS1* thuộc về tuỵ, *CKM* thuộc về cơ, *KRT1*, một gene của keratin, thuộc về da. Nhưng hàng cuối thì khác. *ACTB* làm ra actin cho bộ xương của tế bào, và mô nào cũng đọc nó. Các nhà sinh học gọi những gene như thế là *gene giữ nhà*. Một loại tế bào là một danh sách chung dài cộng với một danh sách riêng ngắn.

::: lab lab:g2-11-which-tissue (Đây là mô nào?) {kind=data data=tissue-messages hazard=0 minutes=40}
*Câu hỏi.* Bạn có gọi tên được một mô từ các RNA thông tin của nó không?

*Tiên đoán của bạn.* Bạn sẽ hỏi về ba gene nào của bảng trước tiên? Vì sao *RPLP0*, gene của một protein trong ribosome, không giúp gì cho bạn?

*Cách làm.* Ba mẫu đã mất nhãn. Các con số là số bản phiên mã trên một triệu.

| Gene | Protein của nó làm gì | Mẫu X | Mẫu Y | Mẫu Z |
| --- | --- | --- | --- | --- |
| *PGC* | cắt protein trong dạ dày | 0,4 | 11,5 | 2,2 |
| *PRSS1* | cắt protein trong ruột | 1,1 | 78 677 | 7,0 |
| *INS* | insulin | 0,1 | 2 325 | 0,3 |
| *KRT1* | keratin | 14 326 | 1,2 | 1,1 |
| *ALB* | albumin của huyết tương | 0,8 | 323 | 25 201 |
| *HBB* | chuỗi beta của haemoglobin | 40,8 | 16,5 | 367 |
| *RPLP0* | một phần của ribosome | 2 571 | 1 421 | 535 |

1. Gọi tên ba mô.
2. Mẫu Y có hai gene với số đếm cao, cho hai công việc mà những tế bào khác nhau đảm nhận. Điều này nói gì về một "mô"?
3. *HBB* có số đếm ở mỗi mẫu. Trong máu toàn phần, số ấy là 267 405. Giả sử mọi RNA thông tin *HBB* trong Z đến từ máu trong các mạch. Phần nào trong các RNA thông tin của Z đến từ máu?
4. Mở bảng đầy đủ trong thư mục dữ liệu. Bảng có chín mô và 15 gene. Hãy tìm một gene cao ở vỏ thận và gần bằng không ở những nơi khác.

*Điều gì có thể sai.* Một phần không phải là một lượng. Nếu một gene chiếm một phần tư mọi RNA thông tin, thì mỗi gene khác có phần nhỏ đi, ngay cả khi số bản của nó trong tế bào vẫn như cũ. Những người hiến đã mất trước đó nhiều giờ, và một số RNA thông tin phân rã nhanh.
:::

::: check chk:g2-11-lab-tissues
Hãy làm xong @lab:g2-11-which-tissue ra giấy trước. Rồi so bốn câu trả lời của bạn với phần lời giải.
:::

Vậy một mẩu gan có RNA thông tin của haemoglobin, mà không tế bào gan nào cần làm ra chúng. Máu đã đem chúng tới. Một mô là một hỗn hợp. Các phương pháp mới hơn đếm RNA thông tin của từng tế bào một, và Tập G12 nói về chúng.

## Làm ra ở một mô, hay bị phá huỷ ở mọi mô khác?

Một danh sách RNA thông tin không nói sự khác nhau từ đâu mà có. Hãy nghĩ tới hai ý đối nhau. Theo ý thứ nhất, tế bào nào cũng chép mọi gene thành RNA, rồi phần lớn tế bào phá huỷ thứ chúng không cần. Theo ý thứ hai, chính việc chép đã khác nhau. Các vi khuẩn ở Chương 10 tiết kiệm ngay từ bước đầu. Chúng ta có như vậy không?

::: evidence ev:g2-11-made-in-the-nucleus (RNA thông tin của gan được làm ra trong nhân tế bào gan)
*Câu hỏi.* Gene của một protein ở gan có được chép trong nhân của các mô khác nữa không?

*Phương pháp.* Eva Derman, James Darnell và cộng sự lấy nhân ra khỏi tế bào gan và tế bào não. Những chuỗi RNA đã khởi đầu còn dài thêm một lúc ngắn trong ống nghiệm, và chúng nhận các chữ phóng xạ. Sau đó RNA mới được đem ghép với các bản sao DNA của những RNA thông tin chỉ có ở gan hoặc chủ yếu có ở gan [@derman1981].

*Đối chứng.* Cùng một cách làm với nhân của mỗi mô, nên một trình tự sáng lên với mô này mà không sáng với mô kia cho thấy sự khác nhau ở việc chép.

*Kết quả.* RNA mới của các gene này chỉ đến từ nhân của gan.

*Loại trừ.* Với các gene này, rằng tế bào não làm ra RNA thông tin rồi phá huỷ nó.

*Còn bỏ ngỏ.* Phép thử chỉ bao gồm vài RNA thông tin. Các gene khác được điều khiển muộn hơn, trên đường từ RNA tới protein.
:::

Vậy với nhiều gene, công tắc chính nằm ở đúng chỗ của nó trong vi khuẩn, tức là ở [[transcription>|sự phiên mã]]. Đó không phải là chỗ duy nhất. Một tế bào có thể cắt một RNA thông tin theo nhiều cách (Chương 6, Hoàn thiện RNA) và để nó sống lâu hay không (Chương 12, Các RNA nhỏ). Nó có thể đọc RNA ấy nhiều lần hay ít lần (Chương 8, Dịch mã), và nó có thể phá huỷ protein. Mỗi bước đều nâng lên hay hạ xuống được lượng cuối cùng.

## Những nơi DNA không giống nhau

"Mọi tế bào có cùng DNA" là một quy tắc tốt, với những ngoại lệ đã biết. Tế bào B và tế bào T cắt và nối vài gene của chúng, như bạn đã thấy. Hồng cầu trưởng thành của động vật có vú không có nhân. Một trứng hay một tinh trùng có một bộ chứ không phải hai. Và tế bào nào cũng có vài đột biến riêng, vì việc sao chép mắc lỗi. Không điều nào trong số này giải thích vì sao tế bào gan đọc *ALB* còn tế bào da đọc *KRT1*. Lí do phải nằm ở những gì ngồi trên DNA.

::: check chk:g2-11-reads-three-genes
Một mẫu của bảo tàng có số đếm cao cho *CKM* và *HBB*, và gần bằng không cho *ALB*. Hãy gọi tên mô. Lời giải thích đơn giản nhất cho *HBB* là gì?
:::

::: check chk:g2-11-two-ideas
Trong một thí nghiệm thứ hai, bạn thấy RNA mới của gene Q trong nhân của gan và của não, nhưng RNA thông tin hoàn chỉnh chỉ có ở gan. Bạn kết luận gì về gene Q?
:::
